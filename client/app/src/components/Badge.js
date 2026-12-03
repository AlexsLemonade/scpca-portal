import React from 'react'
import { Box, Paragraph } from 'grommet'
import Kit from '../images/badges/kit.svg'
import Modality from '../images/badges/modality.svg'
import NumberSVG from '../images/badges/number.svg'
import SeqUnit from '../images/badges/seq-unit.svg'
import Samples from '../images/badges/samples.svg'

const badges = {
  Kit,
  Modality,
  Number: NumberSVG,
  SeqUnit,
  Samples
}

export const Badge = ({ badge, label, className, children }) => {
  const BadgeSVG = badges[badge]
  return (
    <Box direction="row" align="center" className={className}>
      <Box width="24px" flex={false}>
        <BadgeSVG role="presentation" aria-hidden="true" focusable="false" />
      </Box>
      <Paragraph margin={{ left: 'small' }}>{label}</Paragraph>
      {children}
    </Box>
  )
}

export default Badge
