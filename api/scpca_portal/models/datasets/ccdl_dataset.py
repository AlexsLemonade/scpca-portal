from typing import Dict, List

from django.db import models
from django.db.models import QuerySet

from typing_extensions import Self

from scpca_portal import ccdl_datasets, utils
from scpca_portal.config.logging import get_and_configure_logger
from scpca_portal.enums import CCDLDatasetNames, Modalities
from scpca_portal.models.datasets.base import DatasetABC
from scpca_portal.models.project import Project

logger = get_and_configure_logger(__name__)


class CCDLDataset(DatasetABC):
    class Meta:
        db_table = "ccdl_datasets"
        get_latest_by = "updated_at"
        ordering = ["updated_at"]

    ccdl_name = models.TextField(choices=CCDLDatasetNames.choices)
    ccdl_project_id = models.TextField(null=True)
    ccdl_modality = models.TextField(choices=Modalities.choices, null=True)
    ccdl_is_merged = models.BooleanField()

    def __str__(self) -> str:
        return (
            f"CCDL Dataset {self.id}: "
            f"{self.ccdl_project_id if self.ccdl_project_id else 'PORTAL WIDE'} {self.ccdl_name}"
        )

    @classmethod
    def get_or_find(
        cls, ccdl_name: CCDLDatasetNames, project_id: str | None = None
    ) -> tuple[Self, bool]:
        if dataset := cls.objects.filter(ccdl_name=ccdl_name, ccdl_project_id=project_id).first():
            return dataset, True

        dataset = cls(ccdl_name=ccdl_name, ccdl_project_id=project_id)
        dataset.ccdl_modality = dataset.ccdl_type["modality"]
        dataset.ccdl_is_merged = ccdl_name in ccdl_datasets.MERGED_TYPE_NAMES
        dataset.format = dataset.ccdl_type["format"]
        dataset.data = dataset.current_data
        return dataset, False

    @property
    def current_data(self) -> Dict:
        projects = Project.objects.all()
        if self.ccdl_project_id:
            projects = projects.filter(scpca_id=self.ccdl_project_id)

        data = {}
        for project in projects:
            samples = project.samples.all()
            if self.ccdl_type.get("excludes_multiplexed"):
                samples = samples.filter(has_multiplexed_data=False)

            modality = self.ccdl_type.get("modality")
            # don't add projects to data attribute that don't have data
            if modality and not samples.filter(libraries__modality=modality).exists():
                continue

            data[project.scpca_id] = {
                # single cell modality files get bulk, but not spatial and all metadata files
                "includes_bulk": modality == Modalities.SINGLE_CELL,
                Modalities.SINGLE_CELL: [],
                Modalities.SPATIAL: [],
            }

            single_cell_sample_ids = samples.filter(
                libraries__modality=Modalities.SINGLE_CELL
            ).values_list("scpca_id", flat=True)
            spatial_sample_ids = samples.filter(libraries__modality=Modalities.SPATIAL).values_list(
                "scpca_id", flat=True
            )

            match modality:
                case Modalities.SINGLE_CELL:
                    data[project.scpca_id][modality] = (
                        list(single_cell_sample_ids)
                        if not self.ccdl_type.get("includes_merged")
                        else "MERGED"
                    )
                case Modalities.SPATIAL:
                    data[project.scpca_id][modality] = list(spatial_sample_ids)
                case _:  # All metadata case
                    data[project.scpca_id][Modalities.SINGLE_CELL] = list(single_cell_sample_ids)
                    data[project.scpca_id][Modalities.SPATIAL] = list(spatial_sample_ids)
        return data

    @property
    def ccdl_type(self) -> Dict:
        return ccdl_datasets.TYPES.get(self.ccdl_name, {})

    @property
    def is_valid(self) -> bool:
        if not self.ccdl_project_id and self.ccdl_name not in ccdl_datasets.PORTAL_TYPE_NAMES:
            return False

        if not self.libraries.exists():
            return False

        return self.projects.filter(**self.ccdl_type.get("constraints", {})).exists()

    @classmethod
    def create_or_update_ccdl_datasets(
        cls, *, ignore_hash: bool = False
    ) -> tuple[List[Self], List[Self]]:
        """
        Iterates over all possible project and portal wide ccdl datasets,
        and creates or updates and susequently returns the valid ones.
        """
        ccdl_project_ids = list(Project.objects.values_list("scpca_id", flat=True))
        portal_wide_ccdl_project_id = None
        dataset_ccdl_project_ids = [*ccdl_project_ids, portal_wide_ccdl_project_id]

        created_datasets = []
        updated_datasets = []
        for ccdl_name in ccdl_datasets.TYPES:
            for ccdl_project_id in dataset_ccdl_project_ids:
                dataset, found = cls.get_or_find(ccdl_name, ccdl_project_id)

                if found:
                    dataset.data = dataset.current_data
                    if dataset.is_hash_unchanged and not ignore_hash:
                        continue
                    updated_datasets.append(dataset)
                else:
                    if not dataset.is_valid:
                        continue
                    created_datasets.append(dataset)

                # TODO: This should be optimized with bulk create and bulk update.
                # This can be accomplished by adding a custom manager which implements custom
                # bulk_create and bulk_update methods that preserve the cached attrs saving logic.
                dataset.save()

        return created_datasets, updated_datasets

    def purge(self) -> None:
        """Purges the dataset and its computed file from the db and s3."""
        if self.computed_file:
            self.computed_file.purge(delete_from_s3=True)
        self.delete()

    @classmethod
    def purge_project_datasets(cls, scpca_id: str) -> int:
        """
        Purges all ccdl datasets for the passed project id.
        Returns the number of purged datasets.
        """
        purged_count = 0
        for dataset in cls.objects.filter(ccdl_project_id=scpca_id):
            logger.info(f"Purging '{dataset}'")
            dataset.purge()
            purged_count += 1

        return purged_count

    @property
    def download_filename(self) -> str:
        output_format = "-".join(self.format.split("_")).lower()
        if self.ccdl_modality == Modalities.SPATIAL:
            output_format = "spaceranger"

        date = utils.get_today_string()

        if not self.ccdl_project_id:
            return f"portal-wide_{output_format}_{date}.zip"

        return f"{self.ccdl_project_id}_{output_format}_{date}.zip"

    def get_includes_files_cite_seq(self) -> bool:
        return self.cite_seq_projects.exists()

    @property
    def cite_seq_projects(self) -> QuerySet[Project]:
        """
        Returns all project instances associated with the dataset
        which have cite seq data.
        """
        # Spatial CCDL Datasets don't have cite seq data
        if self.ccdl_modality == Modalities.SPATIAL:
            return Project.objects.none()

        return super().cite_seq_projects

    @property
    def has_publications(self) -> bool:
        projects = Project.objects.filter(publications__isnull=False)

        if self.ccdl_project_id:
            projects.filter(scpca_id=self.ccdl_project_id)
        else:
            # Check against all projects in data for portal-wide datasets
            projects.filter(scpca_id__in=self.data.keys())

        return projects.exists()

    @property
    def tracked_attributes(self) -> list[tuple[str, str | bool]]:
        """
        Returns the model-related attributes tracked as event dimensions.
        Excludes project_id for datasets with no project ID to keep dimension records clean.
        """
        tracked_attributes = [
            ("format", self.format),
            ("ccdl_name", self.ccdl_name),
            ("is_merged", self.ccdl_is_merged),
            ("is_portal_wide", self.ccdl_project_id is None),
            ("has_publications", self.has_publications),
        ]

        if project_id := self.ccdl_project_id:
            tracked_attributes.append(("project_id", project_id))

        return tracked_attributes
