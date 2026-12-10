# UNC Infant 0-1-2 Atlases

Brain atlases of neonates, 1-year-olds and 2-year-olds, built at the University of North Carolina at
Chapel Hill (UNC) by Shi et al. (2011) from 95 infants scanned at each of the three ages: for each
age, an average intensity image, tissue probability maps, a tissue segmentation and a parcellation
into the 90 regions of the AAL atlas. The authors distribute them in their NITRC project "UNC 0-1-2
Infant Atlases" (https://www.nitrc.org/projects/pediatricatlas). TemplateFlow holds the images of
their release V2.3 (2014), which are, byte for byte, those of the current release, V2.6. Each age is
a cohort of this template, with its own folder (`cohort-<N>/`) and its own coordinates.
TemplateFlow's other infant templates (MNIInfant, dhcpVol, dhcpAsym, dhcpSym) are independent of it.

## Participants

The infants took part in a large study of early brain development in normal children at UNC
(Gilmore et al., 2007), approved by the institutional review board of the UNC School of Medicine.
Their parents, recruited during the second trimester of pregnancy at the UNC hospitals, gave written
informed consent; exclusion criteria were abnormalities on fetal ultrasound and major medical or
psychotic illness of the mother. The infants were free of congenital anomalies, metabolic disease
and focal lesions; none was sedated for MRI, and scans with motion artifacts were discarded and
repeated when possible. 95 infants (56 male, 39 female) had complete scans at the three ages, and
the atlas of each age averages the same 95 (Shi et al., 2011).

| Cohort | Age group | Age at MRI (weeks) | Infants | UNC files |
|---|---|---|---|---|
| 1 | neonate | 41.5 ± 1.7 (38.7 to 46.4) | 95 (56 male, 39 female) | `infant-neo*` |
| 2 | 1-year-old | 94.2 ± 3.4 (87.9 to 109.1) | the same 95 | `infant-1yr*` |
| 3 | 2-year-old | 146.2 ± 4.9 (131.4 to 163.4) | the same 95 | `infant-2yr*` |

The ages are mean ± SD (range), from Table 2 of Shi et al. (2011), which gives the infants' age at
birth as 37.9 ± 1.8 weeks (33.4 to 42.1). The paper calls the neonatal range the gestational ages at
the first examination, and the later ranges lie about one and two years after it, so
`tpl-UNCInfant_cohorts.tsv` gives all three as postmenstrual ages (gestational age at birth plus
time since birth). The paper gives the number and sex of the infants for the first scan only; the
cohorts table repeats them for cohorts 2 and 3.

The infants were scanned on a Siemens Allegra, a head-only 3 T scanner, with a circular polarized
head coil:

- T1w: 3D MPRAGE, 160 sagittal slices, TR 1900 ms, TE 4.38 ms, TI 1100 ms, flip angle 7°, 1 mm
  isotropic.
- T2w: turbo spin echo, 70 transverse slices, TR 7380 ms, TE 119 ms, flip angle 150°,
  1.25 × 1.25 × 1.95 mm.

## Methods

Each image was skull-stripped with Brain Surface Extractor (BSE) and corrected by hand in ITK-SNAP,
and corrected for intensity inhomogeneity with N3; the T2-weighted images were resampled to 1 mm.
Each age uses one contrast, the one with the better tissue contrast: "T2 for neonates, and T1 for 1-
and 2-year-olds" (Shi et al., 2011).

Shi et al. (2011) build the atlases in three steps. First, a longitudinal tissue segmentation: each
infant's 2-year-old image was segmented into gray matter, white matter and CSF (adaptive fuzzy
c-means), and these maps guided the segmentation of the same infant's 1-year-old and neonatal
images; a trained rater checked every result. Second, the AAL parcellation was carried to each
infant (see Atlases). Third, for each age, the 95 images were aligned affinely and then by a
feature-based nonlinear groupwise registration (Wu et al., 2012) to a common space of that age, where
the intensity images and tissue maps were averaged and the parcellations fused by majority vote.

The released atlases are newer than the paper. UNC rebuilt them in November 2011, with a new tissue
segmentation (Wang et al., 2013) and the groupwise registration tool GLIRT
(http://www.nitrc.org/projects/glirt/); extended the label maps beyond the brain in February 2012;
converted the atlases to NIfTI, with the origin at the anterior commissure, in March 2013; and in
March 2014 corrected the 2-year-old image with cerebellum, whose cerebellum "appeared slightly
tilted". That is release V2.3. Release V2.4 (August 2020) added the license.

The atlases are on a grid of 181 × 217 × 181 voxels of 1 mm, with the anterior commissure at the
world origin, voxel (90, 126, 72) counted from 1 (the paper gives 180 slices along z). UNC stores the
segmentation with the values 10, 150 and 250, and the CSF, gray matter and white matter probability
maps as integers up to 10, 150 and 250. No source states what these values mean: that 10 is CSF,
150 gray matter and 250 white matter, the reading of `tpl-UNCInfant_desc-cerebrum_dseg.tsv`, is
inferred from the maxima of the maps. The segmentation is non-zero only inside UNC's image without
cerebellum, and TemplateFlow names it `desc-cerebrum`. Each age also has an average segmentation,
`infant-*-avgseg`, that neither release document lists.

## Atlases

The AAL parcellation of each age (`atlas-AAL`) labels the 90 cerebral regions, 45 per hemisphere,
of the AAL atlas (Tzourio-Mazoyer et al., 2002), which UNC carried from the MNI single-subject brain
to each infant through the infant's 2-year-old image, and fused by majority vote. Since 2012 its
labels reach beyond the brain. [docs/atlases/AAL.md](docs/atlases/AAL.md) describes how it was made,
its table and its license.

## Files

Oscar Esteban added the files to TemplateFlow in December 2020 (templateflow/templateflow#82,
templateflow/templateflow#83), from release V2.3 (`UNCInfant012Atlas_20140325.tar.gz`, posted on
NITRC on 2014-04-18). The 27 images of V2.6 (January 2024, `UNCInfant012Atlases-2022-10-21.zip`)
are the same, so TemplateFlow 2.0 records version 2.6 (`template_description.json` gave
"2.3-20130325"). V2.6 also holds a folder `Register-Atlas-Into-MNI-Standard-Space/`, with 25 of the
images on another grid and three affine transforms, which no release document describes and
TemplateFlow does not hold.

TemplateFlow's copies keep UNC's grid. The intensity images and the segmentations hold UNC's values;
the probability maps do not:

- The tissue probability maps are UNC's divided by 10, 150 and 250, so they read 0 to 1. The CSF
  maps have 11 levels, in steps of 0.1, as UNC's.
- `label-all_probseg` is UNC's average segmentation divided by 250: about (10 CSF + 150 GM + 250 WM)
  / 250 of the cohort's probability maps, an average of label values (0, 0.04, 0.6 and 1), not a
  probability (see its JSON sidecar).

The intensity images hold UNC's int16 values since December 2026 (`scripts/restore_t1w.py`). The
copies of 2020 held trunc(1e4 x / P) of UNC's values x, P being the 99.9th percentile of each file,
so that each file had its own scale; the mapping was strictly increasing and merged no two values,
so only the scale changes.

Three files per cohort are TemplateFlow's own, made in 2020. The brain masks are each cohort's
`desc-brain` image (UNC's withCerebellum image) above a threshold: 515 for the neonates
(`desc-brain_T2w`), 119 and 186 for cohorts 2 and 3 (`desc-brain_T1w`). `scripts/softbrainmask.py`
makes `label-brain_probseg` from the brain mask and the cohort's former `label-cerebrum_probseg`
(below), and `desc-BrainCerebellumExtraction_mask`, a wide mask, by closing the brain mask and
dilating it three times; run again, it reproduces both files for cohorts 1 and 2, but not for cohort
3.

In December 2026, besides the intensity values, the sform and qform codes of all images became 5
(template) instead of 4 (MNI152), since each age has coordinates of its own (UNC's files have sform
code 1 and qform code 0), and the six segmentations are now stored as int16 instead of uint8, with
the same labels (`scripts/set_xform_codes.py`, `scripts/set_storage.py`; see `CHANGES`). The other
images keep their data. TemplateFlow 2.0 renames the three neonatal intensity images from `T1w` to
`T2w`: the neonatal atlas comes from T2-weighted images (Shi et al., 2011), and in it white matter
is brighter than gray matter, as in neonatal T2-weighted images. It also adds `res-1` to every name,
renames the masks from `label-` to `desc-` and drops `desc-avgseg`; the old names still serve the
same files. It removes the three `label-cerebrum_probseg` files, which TemplateFlow made in 2020
with no record of how: each was clip(x / Q, 0, 1), x being the cohort's `desc-cerebrum` image and Q
716, 205 and 272, the 25th percentile of its non-zero values, so they held intensities, not
probabilities. Their old names stay available to released clients, and anyone can compute the same
maps from `desc-cerebrum`.

| Files (in `cohort-<N>/`) | Content | UNC file |
|---|---|---|
| `res-1` `T2w` (cohort 1), `T1w` (cohorts 2, 3) | Intensity average with skull | `infant-*-withSkull` |
| `res-1` `desc-brain_T2w`, `desc-brain_T1w` | The same without skull | `infant-*-withCerebellum` |
| `res-1` `desc-cerebrum_T2w`, `desc-cerebrum_T1w` | The same without skull or cerebellum | `infant-*` |
| `res-1` `desc-cerebrum_dseg` | Tissue segmentation (10, 150, 250) | `infant-*-seg` |
| `res-1` `label-{CSF,GM,WM}_probseg` | Tissue probability maps | `infant-*-seg-{csf,gm,wm}` |
| `res-1` `label-all_probseg` | Average segmentation, divided by 250 | `infant-*-avgseg` |
| `atlas-AAL_res-1_dseg` | AAL parcellation (above) | `infant-*-aal` |
| `res-1` `desc-brain_mask`, `desc-BrainCerebellumExtraction_mask`, `label-brain_probseg` | Made by TemplateFlow (above) | none |

## License

CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`, the text of the `LICENSE` of UNC's V2.6 package), which UNC
states since V2.4: "The atlases are distributed under the Creative Commons Attribution license. See
LICENSE." V2.3, whose images TemplateFlow holds, stated instead: "The package is available free to
the public for the academic research purpose. Note the ownership, copyright, and all rights are
retained by UNC-Chapel Hill." V2.6 holds the same images under CC BY 4.0. The AAL maps derive from an
atlas under the GNU General Public License; see [docs/atlases/AAL.md](docs/atlases/AAL.md).

## References

- Gilmore JH, Lin W, Prastawa MW, Looney CB, Vetsa YSK, Knickmeyer RC, Evans DD, Smith JK, Hamer RM,
  Lieberman JA, Gerig G (2007). Regional gray matter growth, sexual dimorphism, and cerebral
  asymmetry in the neonatal brain. J Neurosci 27(6):1255-1260.
  https://doi.org/10.1523/JNEUROSCI.3339-06.2007
- Shi F, Yap P-T, Wu G, Jia H, Gilmore JH, Lin W, Shen D (2011). Infant brain atlases from neonates
  to 1- and 2-year-olds. PLoS One 6(4):e18746. https://doi.org/10.1371/journal.pone.0018746
- Tzourio-Mazoyer N, Landeau B, Papathanassiou D, Crivello F, Etard O, Delcroix N, Mazoyer B,
  Joliot M (2002). Automated anatomical labeling of activations in SPM using a macroscopic
  anatomical parcellation of the MNI MRI single-subject brain. NeuroImage 15(1):273-289.
  https://doi.org/10.1006/nimg.2001.0978
- Wang L, Shi F, Yap P-T, Lin W, Gilmore JH, Shen D (2013). Longitudinally guided level sets for
  consistent tissue segmentation of neonates. Hum Brain Mapp 34(4):956-972.
  https://doi.org/10.1002/hbm.21486
- Wu G, Wang Q, Jia H, Shen D (2012). Feature-based groupwise registration by hierarchical anatomical
  correspondence detection. Hum Brain Mapp 33(2):253-271. https://doi.org/10.1002/hbm.21209
