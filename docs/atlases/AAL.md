# AAL: the infant AAL atlas

The infant AAL atlas of Shi et al. (2011) labels, on the atlas of each age (neonates, 1-year-olds,
2-year-olds), the 90 regions of the Automated Anatomical Labeling (AAL) atlas of Tzourio-Mazoyer et
al. (2002): 45 regions per hemisphere, of the cerebral cortex and of the caudate, putamen, pallidum,
thalamus, hippocampus and amygdala, with odd labels on the left and even labels on the right. It has
no cerebellar labels. UNC's release documents call it the "Label map with 90 ROIs" (V2.3) and the
"ROI label map" (V2.6).

## Methods

AAL was defined on the MNI single-subject brain, Colin27, an average of 27 scans of one person, with
45 regions per hemisphere drawn using the main sulci as landmarks. To carry it to the infants, Shi et
al. (2011) used each infant's 2-year-old image as a bridge, to avoid registering the adult brain
directly to neonatal images. They registered Colin27 to each 2-year-old image with HAMMER (Shen and
Davatzikos, 2002), a hierarchical nonlinear registration driven by the segmented images, warped the
AAL map with it, and propagated the result to the same infant's 1-year-old and neonatal images with
the longitudinal deformations of their tissue segmentation step. In each age group, the infants'
maps were then aligned by the groupwise registration that builds the atlas and fused by voxel-wise
majority voting, what the authors call an "indirect fusion approach".

UNC rebuilt the atlases in November 2011, with a new tissue segmentation and a new groupwise
registration tool (see the template's README), and in February 2012 widened the labels: "Label
coverage is enlarged beyond the brain region for better coverage of individual brains after
alignment. To calculate ROI volumes, use individual segmentation images as masks to trim the
labels." (V2.6 release document).

## Evaluation

Shi et al. (2011) tested the consistency of the propagated labels with atlases built from 75 of the
95 infants. They registered each atlas to the neonatal, 1-year-old and 2-year-old scans of each of
the other 20 infants with SPM5, carried its parcellation to those scans, and compared the three maps
of each infant, brought into one space with the longitudinal correspondences, by their Dice ratios.
For every pair of ages, the age-matched UNC atlases gave labels significantly more consistent (p <
0.05) than three atlases used for all ages: a 1-year-old and a young-children atlas of the
Cincinnati Children's Hospital Medical Center, onto which the authors warped AAL, and the adult ICBM
atlas. The paper reports the results in a figure, and says that "The 116 labels were compared across
the age groups"; the released maps have 90. The evaluation predates UNC's update of November 2011;
UNC's release documents report no evaluation of their own.

## Files

- `cohort-<N>/tpl-UNCInfant_cohort-<N>_atlas-AAL_res-1_dseg.nii.gz` (N = 1, 2, 3): UNC's
  `infant-neo-aal`, `infant-1yr-aal` and `infant-2yr-aal`, on the 1 mm grid of each cohort, with
  UNC's labels; stored as uint8 until December 2026, as int16 since.
- `tpl-UNCInfant_atlas-AAL_dseg.tsv`: one row per region, with the BIDS columns `index`, `name` and
  `abbreviation`, new in TemplateFlow 2.0. The rows are those of Table 2 of UNC's V2.3 release
  document ("Regions of interest (ROI) defined in the infant-AAL template."), verbatim. The table of
  the V2.6 document gives "ORBsupb-L/R" for regions 5 and 6, presumably a typo; TemplateFlow keeps
  V2.3's "ORBsup-L" and "ORBsup-R".
- `atlas-AAL_description.json` and the row `atlas-AAL` of `tpl-UNCInfant_atlases.tsv`: its name,
  license, authors and references.

UNC distributes the three maps with the atlases in its NITRC project
https://www.nitrc.org/projects/pediatricatlas.

## License

CC BY 4.0 (`CC-BY-4.0`), the license of UNC's package since release V2.4: "The atlases are
distributed under the Creative Commons Attribution license. See LICENSE." (V2.6 release document).
The original AAL is distributed by its authors, the Groupe d'Imagerie Neurofonctionnelle
(https://www.gin.cnrs.fr/en/tools/aal/), "available to the scientific community as a copyright
freeware under the terms of the GNU General Public Licence" (readme of AAL for SPM8), with no version
of that license. UNC cites AAL by its paper only, and no source says how the terms of AAL apply to
UNC's infant maps.

## References

- Shen D, Davatzikos C (2002). HAMMER: hierarchical attribute matching mechanism for elastic
  registration. IEEE Trans Med Imaging 21(11):1421-1439. https://doi.org/10.1109/TMI.2002.803111
- Shi F, Yap P-T, Wu G, Jia H, Gilmore JH, Lin W, Shen D (2011). Infant brain atlases from neonates
  to 1- and 2-year-olds. PLoS One 6(4):e18746. https://doi.org/10.1371/journal.pone.0018746
- Tzourio-Mazoyer N, Landeau B, Papathanassiou D, Crivello F, Etard O, Delcroix N, Mazoyer B,
  Joliot M (2002). Automated anatomical labeling of activations in SPM using a macroscopic
  anatomical parcellation of the MNI MRI single-subject brain. NeuroImage 15(1):273-289.
  https://doi.org/10.1006/nimg.2001.0978
