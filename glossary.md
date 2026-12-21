# Glossary

Terms for spatial omics data analysis, grouped by category. Each term has a definition and links to related terms: click one to jump to it. A term that fits more than one category is described under the first, and names the others under *Also in*. The analysis tasks that use these terms are in the [analysis pipeline](pipeline.md).

## Contents

- [Technology](#technology)
- [Sample preparation](#sample-preparation)
- [Microscopy/Imaging](#microscopyimaging)
- [Image analysis](#image-analysis)
- [Downstream analysis](#downstream-analysis)
- [Data types](#data-types)
- [Computing and good practice](#computing-and-good-practice)

## Technology

### modality

The type of molecular or physical readout a technology measures, such as RNA, protein, metabolites or tissue morphology (e.g. H&E).

**Related:** [spatial transcriptomics](#spatial-transcriptomics) · [spatial proteomics](#spatial-proteomics) · [spatial multi-omics](#spatial-multi-omics) · [multimodal integration](#multimodal-integration)

### spatial transcriptomics

Technologies that measure gene expression (RNA) in tissue while keeping the position of each measurement, at the level of spots, cells or individual molecules.

**Related:** [imaging-based spatial transcriptomics](#imaging-based-spatial-transcriptomics) · [sequencing-based spatial transcriptomics](#sequencing-based-spatial-transcriptomics) · [gene panel](#gene-panel) · [count matrix](#count-matrix)

### imaging-based spatial transcriptomics

Spatial transcriptomics in which individual RNA molecules are detected in place by fluorescence microscopy over repeated cycles of hybridization or sequencing, usually for a targeted gene panel (e.g. Xenium, MERSCOPE, CosMx).

**Related:** [single-molecule FISH (smFISH)](#single-molecule-fish-smfish) · [in situ sequencing (ISS)](#in-situ-sequencing-iss) · [combinatorial barcoding](#combinatorial-barcoding) · [spot decoding](#spot-decoding) · [transcript](#transcript)

### sequencing-based spatial transcriptomics

Spatial transcriptomics in which RNA, or probes bound to it, is captured on a surface carrying spatial barcodes and read out by next-generation sequencing, so each read can be mapped back to a spot or bin (e.g. Visium, Stereo-seq).

**Related:** [spatial transcriptomics](#spatial-transcriptomics) · [targeted / untargeted](#targeted--untargeted) · [binning](#binning) · [spot](#spot) · [cell type deconvolution](#cell-type-deconvolution)

### spot

(1) In sequencing-based spatial transcriptomics, a capture area that carries one spatial barcode, e.g. 55 µm across in Visium, and usually covers several cells. (2) In imaging, a small, bright, diffraction-limited signal from one RNA molecule or amplification product, found by spot detection.

*Also in: Image analysis*

**Related:** [sequencing-based spatial transcriptomics](#sequencing-based-spatial-transcriptomics) · [resolution levels (multicellular, single-cell, subcellular)](#resolution-levels-multicellular-single-cell-subcellular) · [spot detection](#spot-detection) · [cell type deconvolution](#cell-type-deconvolution)

### spatial proteomics

Technologies that measure proteins in tissue while keeping their position, most often by multiplexed imaging of antibody-labelled markers, and also by mass spectrometry.

**Related:** [multiplexed imaging](#multiplexed-imaging) · [antibody panel](#antibody-panel) · [marker intensity quantification](#marker-intensity-quantification) · [cell typing](#cell-typing) · [mass spectrometry imaging](#mass-spectrometry-imaging)

### spatial multi-omics

Measuring more than one modality (e.g. RNA and protein, or RNA and morphology) in the same tissue, on the same or on adjacent sections, and relating them in space.

**Related:** [modality](#modality) · [same-section vs adjacent-section multi-omics](#same-section-vs-adjacent-section-multi-omics) · [cross-modality registration](#cross-modality-registration) · [multimodal integration](#multimodal-integration)

### same-section vs adjacent-section multi-omics

Whether different modalities are measured on the same tissue section, giving the same cells in each modality, or on neighboring sections, which needs registration and gives similar but not identical cells.

**Related:** [spatial multi-omics](#spatial-multi-omics) · [serial sections](#serial-sections) · [cross-modality registration](#cross-modality-registration)

### multiplexed imaging

Imaging many markers, often tens to more than a hundred, on the same tissue section, by cyclic staining, barcoded labels or mass spectrometry readout, beyond the few channels of a standard fluorescence microscope.

**Related:** [cyclic immunofluorescence](#cyclic-immunofluorescence) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [multiplexed ion beam imaging (MIBI)](#multiplexed-ion-beam-imaging-mibi) · [DNA-barcoded antibodies](#dna-barcoded-antibodies) · [antibody panel](#antibody-panel)

### cyclic immunofluorescence

Multiplexed protein imaging by repeated cycles of staining with a few fluorescent antibodies, imaging, and removing or inactivating the signal before the next cycle (e.g. CyCIF, MACSima, COMET).

**Related:** [multiplexed imaging](#multiplexed-imaging) · [imaging cycle / round](#imaging-cycle--round) · [signal removal (bleaching, elution)](#signal-removal-bleaching-elution) · [reference channel](#reference-channel)

### imaging mass cytometry (IMC)

Multiplexed protein imaging in which tissue stained with metal-tagged antibodies is ablated spot by spot with a laser and the metals are measured by mass cytometry, giving images of around 40 markers at about 1 µm resolution.

**Related:** [metal-tagged antibodies](#metal-tagged-antibodies) · [multiplexed ion beam imaging (MIBI)](#multiplexed-ion-beam-imaging-mibi) · [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi) · [hot pixels](#hot-pixels)

### multiplexed ion beam imaging (MIBI)

Multiplexed protein imaging in which tissue stained with metal-tagged antibodies is scanned with an ion beam and the released metal ions are measured by time-of-flight mass spectrometry.

**Related:** [metal-tagged antibodies](#metal-tagged-antibodies) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi)

### DNA-barcoded antibodies

Antibodies conjugated to short DNA oligonucleotides, so each marker can be read out by hybridizing complementary fluorescent probes in cycles (e.g. PhenoCycler, formerly CODEX) or by sequencing.

*Also in: Sample preparation*

**Related:** [multiplexed imaging](#multiplexed-imaging) · [barcode](#barcode) · [antibody panel](#antibody-panel) · [imaging cycle / round](#imaging-cycle--round)

### metal-tagged antibodies

Antibodies conjugated to isotopically enriched metals, mostly lanthanides, that are read out by mass spectrometry in IMC and MIBI instead of by fluorescence.

*Also in: Sample preparation*

**Related:** [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [multiplexed ion beam imaging (MIBI)](#multiplexed-ion-beam-imaging-mibi) · [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi)

### fluorophore

A fluorescent molecule that absorbs light at one wavelength and emits it at a longer one; used to label antibodies, probes or DNA so they can be detected by fluorescence microscopy.

*Also in: Microscopy/Imaging*

**Related:** [optical channel](#optical-channel) · [photobleaching](#photobleaching) · [spectral overlap / bleed-through](#spectral-overlap--bleed-through) · [autofluorescence](#autofluorescence)

### signal removal (bleaching, elution)

The step in cyclic imaging that removes or inactivates the signal of one cycle before the next, e.g. by photobleaching or chemically inactivating fluorophores, or by stripping (eluting) antibodies or probes.

*Also in: Sample preparation*

**Related:** [cyclic immunofluorescence](#cyclic-immunofluorescence) · [imaging cycle / round](#imaging-cycle--round) · [photobleaching](#photobleaching)

### mass spectrometry imaging

Imaging that records a mass spectrum at each position of a tissue section, giving maps of molecules such as metabolites, lipids or peptides, usually without labels (e.g. MALDI imaging).

**Related:** [modality](#modality) · [targeted / untargeted](#targeted--untargeted) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc)

### targeted / untargeted

Targeted methods measure a predefined set of genes or proteins (a panel); untargeted methods aim to measure all molecules of a type, e.g. the whole transcriptome. Probe-based whole-transcriptome panels (e.g. Visium for FFPE, CosMx WTX) are targeted in design but nearly complete in coverage; untargeted capture, e.g. poly(A) capture in Stereo-seq, can also detect non-coding and unannotated RNA.

**Related:** [gene panel](#gene-panel) · [antibody panel](#antibody-panel) · [panel design](#panel-design)

### single-molecule FISH (smFISH)

Fluorescence in situ hybridization in which many fluorescent probes bind each RNA molecule, so every molecule appears as a diffraction-limited spot that can be counted.

**Related:** [imaging-based spatial transcriptomics](#imaging-based-spatial-transcriptomics) · [probe](#probe) · [spot detection](#spot-detection) · [diffraction limit](#diffraction-limit)

### in situ sequencing (ISS)

Imaging-based transcriptomics in which RNA (or cDNA) is targeted by probes, amplified in place, and its barcode is read out by cycles of sequencing chemistry under a microscope.

**Related:** [imaging-based spatial transcriptomics](#imaging-based-spatial-transcriptomics) · [padlock probe](#padlock-probe) · [rolling circle amplification (RCA)](#rolling-circle-amplification-rca) · [barcode](#barcode) · [spot decoding](#spot-decoding)

### combinatorial barcoding

Encoding many genes with a limited number of colors and imaging rounds by giving each gene a unique combination of signals across rounds (its barcode), as in MERFISH and seqFISH.

**Related:** [barcode](#barcode) · [codebook](#codebook) · [error-correcting code](#error-correcting-code) · [imaging cycle / round](#imaging-cycle--round)

### probe

A short nucleic acid (oligonucleotide) designed to bind a specific RNA or DNA sequence, often carrying a fluorophore or a barcode for readout.

**Related:** [padlock probe](#padlock-probe) · [negative control probe](#negative-control-probe) · [gene panel](#gene-panel) · [fluorophore](#fluorophore)

### padlock probe

A linear probe whose two ends bind next to each other on the target, so they can be ligated into a circle that is then amplified by rolling circle amplification.

**Related:** [probe](#probe) · [rolling circle amplification (RCA)](#rolling-circle-amplification-rca) · [in situ sequencing (ISS)](#in-situ-sequencing-iss)

### rolling circle amplification (RCA)

Copying a circular DNA template many times into one long DNA strand, which forms a bright, localized product that is easy to image.

**Related:** [padlock probe](#padlock-probe) · [signal amplification](#signal-amplification) · [spot detection](#spot-detection)

### signal amplification

Methods that increase the signal per target molecule, e.g. RCA, branched DNA or tyramide signal amplification, so single molecules or low-abundance proteins stand out from background.

**Related:** [rolling circle amplification (RCA)](#rolling-circle-amplification-rca) · [signal-to-noise ratio (SNR)](#signal-to-noise-ratio-snr) · [detection efficiency, sensitivity](#detection-efficiency-sensitivity)

### barcode

A sequence, or pattern of signals, that uniquely identifies a gene, antibody or spatial position, so it can be decoded from the measured data.

**Related:** [codebook](#codebook) · [combinatorial barcoding](#combinatorial-barcoding) · [DNA-barcoded antibodies](#dna-barcoded-antibodies) · [spot decoding](#spot-decoding)

### codebook

The table that maps each barcode (codeword) to its gene, used to decode the signals measured across imaging rounds and channels.

*Also in: Image analysis*

**Related:** [barcode](#barcode) · [error-correcting code](#error-correcting-code) · [blank codeword](#blank-codeword) · [spot decoding](#spot-decoding)

### error-correcting code

A barcode design in which valid codewords differ in several positions, so a single misread signal can be detected or corrected during decoding (e.g. in MERFISH).

*Also in: Image analysis*

**Related:** [codebook](#codebook) · [combinatorial barcoding](#combinatorial-barcoding) · [spot decoding](#spot-decoding)

### negative control probe

A probe that targets a sequence absent from the sample, used to measure non-specific binding and false detections.

**Related:** [blank codeword](#blank-codeword) · [false discovery rate](#false-discovery-rate) · [specificity](#specificity)

### blank codeword

A valid codeword in the codebook that is not assigned to any gene; its detections estimate the rate of false decoding.

*Also in: Image analysis*

**Related:** [codebook](#codebook) · [negative control probe](#negative-control-probe) · [false discovery rate](#false-discovery-rate)

### gene panel

The predefined set of genes measured in a targeted transcriptomics experiment, from tens of genes in some in situ sequencing and smFISH assays to several thousand; probe-based panels that cover nearly all protein-coding genes (about 19,000) also exist.

**Related:** [panel design](#panel-design) · [targeted / untargeted](#targeted--untargeted) · [optical crowding](#optical-crowding) · [marker gene](#marker-gene)

### antibody panel

The set of antibodies, with their markers, clones, labels and cycle order, used in a multiplexed protein imaging experiment.

**Related:** [panel design](#panel-design) · [antibody validation](#antibody-validation) · [marker](#marker) · [imaging cycle / round](#imaging-cycle--round)

### panel design

Choosing the genes or markers of a targeted panel so it answers the biological question, e.g. by covering the expected cell types and states, within technical limits such as optical crowding, signal strength and available channels.

**Related:** [gene panel](#gene-panel) · [antibody panel](#antibody-panel) · [optical crowding](#optical-crowding) · [marker gene](#marker-gene)

### specificity

The extent to which a measured signal comes only from the intended target, and not from off-target binding, cross-reactivity or background.

**Related:** [antibody validation](#antibody-validation) · [negative control probe](#negative-control-probe) · [background](#background) · [detection efficiency, sensitivity](#detection-efficiency-sensitivity)

### dynamic range

The range between the weakest and the strongest signal that can be measured reliably, limited by noise and background at the low end and by saturation at the high end.

*Also in: Microscopy/Imaging*

**Related:** [saturation](#saturation) · [bit depth](#bit-depth) · [signal-to-noise ratio (SNR)](#signal-to-noise-ratio-snr)

### optical crowding

Target molecules so dense that their spots overlap in the image and cannot be detected or decoded separately; it limits panel size and the detection of highly expressed genes in imaging-based transcriptomics.

*Also in: Microscopy/Imaging*

**Related:** [diffraction limit](#diffraction-limit) · [gene panel](#gene-panel) · [spot decoding](#spot-decoding) · [transcript density](#transcript-density)

### resolution levels (multicellular, single-cell, subcellular)

How finely a technology resolves tissue: multicellular (spots or bins that cover several cells, e.g. 55 µm Visium spots), single-cell (features about the size of one cell) or subcellular (features smaller than a cell, from 2 µm bins in Visium HD down to individual molecules in imaging-based methods). Turning subcellular measurements into per-cell data still needs cell segmentation.

*Also in: Microscopy/Imaging*

**Related:** [spatial resolution](#spatial-resolution) · [sequencing-based spatial transcriptomics](#sequencing-based-spatial-transcriptomics) · [binning](#binning) · [subcellular localization](#subcellular-localization)

### detection efficiency, sensitivity

The fraction of target molecules present in the sample that a technology detects; higher sensitivity gives more counts per cell and better detection of lowly expressed genes.

*Also in: Microscopy/Imaging*

**Related:** [specificity](#specificity) · [RNA integrity](#rna-integrity) · [gene panel](#gene-panel) · [count matrix](#count-matrix)

## Sample preparation

### tissue section

A thin slice of tissue, typically 4 to 10 µm thick, mounted on a slide for staining and imaging.

**Related:** [serial sections](#serial-sections) · [FFPE (formalin-fixed paraffin-embedded)](#ffpe-formalin-fixed-paraffin-embedded) · [fresh frozen](#fresh-frozen) · [tissue artifacts (folds, tears, bubbles, debris)](#tissue-artifacts-folds-tears-bubbles-debris)

### serial sections

Consecutive sections cut from the same tissue block, used to measure different modalities on nearly identical tissue or to reconstruct 3D structure.

**Related:** [tissue section](#tissue-section) · [same-section vs adjacent-section multi-omics](#same-section-vs-adjacent-section-multi-omics) · [3D reconstruction](#3d-reconstruction)

### FFPE (formalin-fixed paraffin-embedded)

Tissue fixed with formalin and embedded in paraffin wax, the standard for clinical archives; it preserves morphology well but fragments and cross-links RNA.

**Related:** [fresh frozen](#fresh-frozen) · [antigen retrieval](#antigen-retrieval) · [RNA integrity](#rna-integrity) · [tissue section](#tissue-section)

### fresh frozen

Tissue snap-frozen without fixation, often embedded in OCT, which preserves RNA better than FFPE but morphology less well, and must be stored at -80 °C.

**Related:** [FFPE (formalin-fixed paraffin-embedded)](#ffpe-formalin-fixed-paraffin-embedded) · [RNA integrity](#rna-integrity) · [tissue section](#tissue-section)

### tissue microarray (TMA)

A block containing many small tissue cores from different samples or patients, so they can be sectioned, stained and imaged together on one slide.

**Related:** [TMA dearraying](#tma-dearraying) · [tissue section](#tissue-section) · [batch effect](#batch-effect)

### staining

Applying dyes, antibodies or probes to a tissue section to make specific structures or molecules visible.

**Related:** [antibody panel](#antibody-panel) · [nuclear stain (e.g. DAPI)](#nuclear-stain-eg-dapi) · [H&E image](#he-image) · [immunofluorescence image](#immunofluorescence-image)

### antigen retrieval

A pretreatment, usually with heat or enzymes, that reverses formalin cross-links in FFPE tissue so antibodies can reach their epitopes again.

**Related:** [FFPE (formalin-fixed paraffin-embedded)](#ffpe-formalin-fixed-paraffin-embedded) · [staining](#staining) · [antibody validation](#antibody-validation)

### antibody validation

Testing that an antibody binds its intended target specifically and reproducibly in the tissue and protocol used, e.g. with positive and negative control tissue.

**Related:** [antibody titration](#antibody-titration) · [specificity](#specificity) · [antibody panel](#antibody-panel)

### antibody titration

Testing a range of antibody concentrations to find the one with the best signal-to-noise ratio.

**Related:** [antibody validation](#antibody-validation) · [signal-to-noise ratio (SNR)](#signal-to-noise-ratio-snr) · [saturation](#saturation)

### RNA integrity

How intact the RNA in a sample is, often measured as RIN or DV200; low integrity reduces detection efficiency in spatial transcriptomics.

**Related:** [FFPE (formalin-fixed paraffin-embedded)](#ffpe-formalin-fixed-paraffin-embedded) · [fresh frozen](#fresh-frozen) · [detection efficiency, sensitivity](#detection-efficiency-sensitivity)

### tissue artifacts (folds, tears, bubbles, debris)

Damage or contamination from sample handling that causes false signal or missing tissue, and should be excluded from analysis.

*Also in: Microscopy/Imaging*

**Related:** [artifact detection](#artifact-detection) · [tissue section](#tissue-section) · [quality control](#quality-control)

## Microscopy/Imaging

### field of view

The area of the sample captured by the camera in one image; larger areas are imaged as several fields of view (tiles) and stitched together.

**Related:** [image stitching](#image-stitching) · [tile overlap](#tile-overlap) · [whole-slide image](#whole-slide-image) · [region of interest](#region-of-interest)

### whole-slide image

An image of an entire tissue section or slide, assembled from many tiles and often several gigapixels in size.

**Related:** [field of view](#field-of-view) · [image stitching](#image-stitching) · [multiscale image (image pyramid)](#multiscale-image-image-pyramid) · [tissue detection](#tissue-detection)

### tile overlap

The margin shared by neighboring tiles or fields of view, used to align them during stitching and to avoid cutting objects at tile borders in tiled processing.

*Also in: Image analysis*

**Related:** [field of view](#field-of-view) · [image stitching](#image-stitching) · [tiling](#tiling) · [tiled segmentation](#tiled-segmentation)

### region of interest

A part of the sample selected for imaging or analysis, e.g. a tumor area or a tissue core.

**Related:** [field of view](#field-of-view) · [annotations](#annotations) · [polygons](#polygons) · [distance-based analysis](#distance-based-analysis)

### imaging cycle / round

One iteration of staining or hybridization, imaging and signal removal in a cyclic imaging experiment; each cycle adds a set of markers or barcode bits.

**Related:** [cyclic immunofluorescence](#cyclic-immunofluorescence) · [signal removal (bleaching, elution)](#signal-removal-bleaching-elution) · [reference channel](#reference-channel) · [image registration](#image-registration)

### channel

One intensity plane of a multichannel image, usually holding one marker or stain: an optical channel in fluorescence imaging, or a mass channel in IMC and MIBI. In cyclic imaging, each combination of imaging cycle and optical channel becomes its own channel.

*Also in: Image analysis*

**Related:** [optical channel](#optical-channel) · [marker](#marker) · [imaging cycle / round](#imaging-cycle--round) · [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi)

### optical channel

One combination of excitation and emission filters (one color) in which an image is acquired; each channel normally records one fluorophore.

**Related:** [channel](#channel) · [fluorophore](#fluorophore) · [marker](#marker) · [spectral overlap / bleed-through](#spectral-overlap--bleed-through) · [chromatic aberration](#chromatic-aberration)

### reference channel

A channel imaged in every cycle, usually the nuclear stain, used to register the images of different cycles to each other.

*Also in: Image analysis*

**Related:** [nuclear stain (e.g. DAPI)](#nuclear-stain-eg-dapi) · [imaging cycle / round](#imaging-cycle--round) · [image registration](#image-registration)

### nuclear stain (e.g. DAPI)

A dye that binds DNA and marks cell nuclei, e.g. DAPI or Hoechst, or in IMC an iridium DNA intercalator; used for nucleus segmentation and as the reference channel for registration.

**Related:** [nucleus segmentation](#nucleus-segmentation) · [reference channel](#reference-channel) · [staining](#staining)

### membrane / cell boundary stain

A stain for cell membranes or cytoplasm, e.g. antibodies against membrane proteins, that marks cell outlines and helps segment whole cells and not only nuclei.

**Related:** [cell segmentation](#cell-segmentation) · [nuclear stain (e.g. DAPI)](#nuclear-stain-eg-dapi) · [staining](#staining)

### marker

A gene or protein whose level identifies a cell type, cell state or structure; in multiplexed imaging, also the target of one antibody or probe channel.

**Related:** [marker gene](#marker-gene) · [antibody panel](#antibody-panel) · [marker positivity](#marker-positivity) · [optical channel](#optical-channel)

### spatial resolution

The smallest distance between two points that can still be told apart in the data, set by the optics, the pixel size or the spot or bin size of the technology.

**Related:** [pixel size](#pixel-size) · [diffraction limit](#diffraction-limit) · [resolution levels (multicellular, single-cell, subcellular)](#resolution-levels-multicellular-single-cell-subcellular)

### pixel size

The physical distance in the sample that one image pixel represents (e.g. 0.2 µm per pixel); needed to convert pixel coordinates to physical units.

*Also in: Data types*

**Related:** [spatial resolution](#spatial-resolution) · [coordinate transformation](#coordinate-transformation) · [metadata](#metadata)

### z-stack

A series of images of the same field of view taken at different focal depths, capturing the sample in 3D.

**Related:** [maximum intensity projection](#maximum-intensity-projection) · [out-of-focus blur](#out-of-focus-blur) · [3D reconstruction](#3d-reconstruction) · [object tracking](#object-tracking)

### point spread function (PSF)

The image a microscope produces of a single point of light; it describes the blur introduced by the optics and is used in deconvolution.

**Related:** [image deconvolution](#image-deconvolution) · [diffraction limit](#diffraction-limit) · [spatial resolution](#spatial-resolution)

### diffraction limit

The smallest distance, roughly 200 to 300 nm laterally for visible light, at which a conventional light microscope can separate two point sources.

**Related:** [point spread function (PSF)](#point-spread-function-psf) · [spatial resolution](#spatial-resolution) · [optical crowding](#optical-crowding)

### signal-to-noise ratio (SNR)

The strength of the true signal relative to background and noise; with a low SNR, markers or spots are hard to separate from background.

*Also in: Image analysis*

**Related:** [background](#background) · [antibody titration](#antibody-titration) · [image denoising](#image-denoising) · [quality control](#quality-control)

### background

Signal that does not come from the target, e.g. from autofluorescence, non-specific binding or the camera offset.

**Related:** [autofluorescence](#autofluorescence) · [background subtraction](#background-subtraction) · [signal-to-noise ratio (SNR)](#signal-to-noise-ratio-snr)

### autofluorescence

Fluorescence emitted by the tissue itself, e.g. by collagen, elastin, red blood cells or lipofuscin, independent of the stains; it adds background to fluorescence images.

**Related:** [background](#background) · [background subtraction](#background-subtraction) · [fluorophore](#fluorophore)

### photobleaching

Permanent loss of fluorescence of a fluorophore after exposure to light; unwanted during imaging, but used on purpose to remove signal between cycles.

**Related:** [fluorophore](#fluorophore) · [signal removal (bleaching, elution)](#signal-removal-bleaching-elution)

### spectral overlap / bleed-through

Signal of one fluorophore that is also recorded in the channel of another, because their emission spectra overlap.

**Related:** [fluorophore](#fluorophore) · [optical channel](#optical-channel) · [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi) · [spectral unmixing](#spectral-unmixing)

### channel spillover (IMC, MIBI)

Signal of one metal isotope that appears in the channel of another mass, due to isotopic impurities, oxidation or neighboring masses.

**Related:** [spillover compensation](#spillover-compensation) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [spectral overlap / bleed-through](#spectral-overlap--bleed-through)

### hot pixels

Single pixels with abnormally high values caused by detector defects or noise, common in IMC and MIBI images.

**Related:** [image denoising](#image-denoising) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [multiplexed ion beam imaging (MIBI)](#multiplexed-ion-beam-imaging-mibi)

### chromatic aberration

A shift or blur between channels because the optics focus different wavelengths slightly differently, which misaligns signals across colors.

**Related:** [optical channel](#optical-channel) · [image registration](#image-registration)

### uneven illumination (vignetting, shading)

Intensity that varies systematically across a field of view, usually darker at the edges, which leaves visible tile borders after stitching.

**Related:** [illumination correction (flat-field correction)](#illumination-correction-flat-field-correction) · [field of view](#field-of-view) · [image stitching](#image-stitching)

### saturation

Signal above the maximum value the detector or image format can store, so bright regions are clipped and true intensity differences are lost.

**Related:** [dynamic range](#dynamic-range) · [bit depth](#bit-depth) · [antibody titration](#antibody-titration)

### bit depth

The number of bits used to store each pixel value (e.g. 8, 12 or 16), which sets how many intensity levels an image can hold.

*Also in: Data types*

**Related:** [dynamic range](#dynamic-range) · [saturation](#saturation) · [intensity normalization](#intensity-normalization)

### out-of-focus blur

Blur in regions that were not in the focal plane during imaging, which lowers resolution and can hide spots or cell borders.

**Related:** [z-stack](#z-stack) · [image deconvolution](#image-deconvolution) · [focus selection](#focus-selection) · [artifact detection](#artifact-detection)

### H&E image

A brightfield image of tissue stained with hematoxylin, which colors nuclei blue-purple, and eosin, which colors cytoplasm and extracellular matrix pink; the standard stain in histopathology.

**Related:** [staining](#staining) · [immunofluorescence image](#immunofluorescence-image) · [cross-modality registration](#cross-modality-registration)

### immunofluorescence image

A fluorescence image of tissue stained with antibodies carrying fluorophores, directly or through secondary antibodies, showing where specific proteins are.

**Related:** [staining](#staining) · [H&E image](#he-image) · [cyclic immunofluorescence](#cyclic-immunofluorescence)

## Image analysis

### pyramid generation

Building a multiscale image (image pyramid) by repeatedly downsampling the full-resolution image, so it can be viewed and processed quickly at any zoom level.

*Also in: Data types*

**Related:** [multiscale image (image pyramid)](#multiscale-image-image-pyramid) · [whole-slide image](#whole-slide-image) · [interactive visualization](#interactive-visualization)

### image preprocessing

Steps that correct and prepare raw images before analysis, such as illumination correction, stitching, registration of imaging cycles, background subtraction and denoising.

**Related:** [illumination correction (flat-field correction)](#illumination-correction-flat-field-correction) · [background subtraction](#background-subtraction) · [image denoising](#image-denoising) · [image stitching](#image-stitching) · [image registration](#image-registration)

### illumination correction (flat-field correction)

Correcting uneven illumination across fields of view by subtracting a dark-field profile (the camera offset) and dividing by an estimated flat-field profile, e.g. with BaSiC; usually done on the tiles before stitching.

**Related:** [uneven illumination (vignetting, shading)](#uneven-illumination-vignetting-shading) · [image stitching](#image-stitching) · [image preprocessing](#image-preprocessing)

### background subtraction

Removing background signal from images, e.g. by subtracting a blank cycle, a smoothed estimate of the background or a constant offset.

**Related:** [background](#background) · [autofluorescence](#autofluorescence) · [image preprocessing](#image-preprocessing)

### image denoising

Reducing random noise in images while keeping the true signal, with filters or trained models.

**Related:** [hot pixels](#hot-pixels) · [image filtering](#image-filtering) · [signal-to-noise ratio (SNR)](#signal-to-noise-ratio-snr)

### spillover compensation

Correcting mass cytometry images for channel spillover with a spillover matrix, usually measured on single-stained controls.

**Related:** [channel spillover (IMC, MIBI)](#channel-spillover-imc-mibi) · [imaging mass cytometry (IMC)](#imaging-mass-cytometry-imc) · [image preprocessing](#image-preprocessing) · [spectral unmixing](#spectral-unmixing)

### spectral unmixing

Separating the signals of fluorophores with overlapping emission spectra, and of autofluorescence, by modeling each pixel as a mix of known reference spectra; used for multispectral immunofluorescence.

**Related:** [spectral overlap / bleed-through](#spectral-overlap--bleed-through) · [autofluorescence](#autofluorescence) · [spillover compensation](#spillover-compensation) · [image preprocessing](#image-preprocessing)

### contrast enhancement

Adjusting the intensity range of an image, e.g. by percentile clipping or adaptive histogram equalization (CLAHE), so structures are easier to see or segment. It changes relative intensities, so measure marker levels on the image without contrast enhancement.

**Related:** [intensity normalization](#intensity-normalization) · [segmentation](#segmentation) · [interactive visualization](#interactive-visualization)

### intensity normalization

Rescaling image intensities to a common range or distribution so they can be compared across channels, cycles, tiles or samples.

**Related:** [contrast enhancement](#contrast-enhancement) · [normalization](#normalization) · [batch effect](#batch-effect)

### image filtering

Computing each pixel from its neighborhood, e.g. Gaussian, median or min-max filtering, to reduce noise or remove background.

**Related:** [image denoising](#image-denoising) · [background subtraction](#background-subtraction) · [image preprocessing](#image-preprocessing)

### maximum intensity projection

Combining a z-stack into one 2D image by keeping, for each pixel, the highest value across all focal planes.

**Related:** [z-stack](#z-stack) · [focus selection](#focus-selection) · [spot detection](#spot-detection)

### focus selection

Choosing the sharpest focal plane of a z-stack for each field of view or region, or combining the sharpest parts of several planes (extended depth of field), to get one in-focus 2D image.

**Related:** [z-stack](#z-stack) · [maximum intensity projection](#maximum-intensity-projection) · [out-of-focus blur](#out-of-focus-blur)

### tissue detection

Finding the part of an image that contains tissue, as opposed to empty slide, to restrict processing and analysis to it.

**Related:** [whole-slide image](#whole-slide-image) · [artifact detection](#artifact-detection) · [semantic segmentation](#semantic-segmentation)

### artifact detection

Finding regions with tissue artifacts, staining problems or imaging defects, such as folds, debris or out-of-focus areas, so they can be excluded from analysis.

**Related:** [tissue artifacts (folds, tears, bubbles, debris)](#tissue-artifacts-folds-tears-bubbles-debris) · [out-of-focus blur](#out-of-focus-blur) · [tissue detection](#tissue-detection) · [quality control](#quality-control)

### TMA dearraying

Locating each core in an image of a tissue microarray and linking it to its sample, often cropping each core into its own image.

**Related:** [tissue microarray (TMA)](#tissue-microarray-tma) · [object detection](#object-detection)

### image deconvolution

Computationally reversing the blur of the point spread function to sharpen an image and improve contrast, e.g. before spot detection. Not to be confused with cell type deconvolution.

**Related:** [point spread function (PSF)](#point-spread-function-psf) · [image preprocessing](#image-preprocessing) · [spot detection](#spot-detection) · [cell type deconvolution](#cell-type-deconvolution)

### image stitching

Combining overlapping tiles or fields of view into one large image, using their stage positions and the image content in the overlaps.

**Related:** [field of view](#field-of-view) · [tile overlap](#tile-overlap) · [illumination correction (flat-field correction)](#illumination-correction-flat-field-correction) · [whole-slide image](#whole-slide-image)

### tiling

Splitting a large image into smaller tiles or chunks so it can be processed piece by piece, in parallel or with limited memory.

**Related:** [tile overlap](#tile-overlap) · [tiled segmentation](#tiled-segmentation) · [chunk](#chunk) · [out-of-core processing](#out-of-core-processing)

### segmentation

Dividing an image into meaningful regions, most often finding the pixels that belong to each nucleus or cell.

**Related:** [nucleus segmentation](#nucleus-segmentation) · [cell segmentation](#cell-segmentation) · [instance segmentation](#instance-segmentation) · [semantic segmentation](#semantic-segmentation) · [label image/mask](#label-imagemask)

### nucleus segmentation

Segmentation of cell nuclei, usually from a nuclear stain such as DAPI; easier and more reliable than whole-cell segmentation.

**Related:** [nuclear stain (e.g. DAPI)](#nuclear-stain-eg-dapi) · [cell segmentation](#cell-segmentation) · [label expansion](#label-expansion)

### cell segmentation

Segmentation of whole cells, including the cytoplasm, usually from a nuclear stain combined with membrane or cytoplasm markers, or by expanding nuclei.

**Related:** [nucleus segmentation](#nucleus-segmentation) · [membrane / cell boundary stain](#membrane--cell-boundary-stain) · [transcript-based segmentation](#transcript-based-segmentation) · [segmentation quality control](#segmentation-quality-control)

### instance segmentation

Segmentation that separates individual objects, e.g. each cell, and gives each its own label.

**Related:** [segmentation](#segmentation) · [semantic segmentation](#semantic-segmentation) · [label image/mask](#label-imagemask)

### semantic segmentation

Segmentation that assigns a class to each pixel, e.g. tissue, tumor or background, without separating individual objects.

**Related:** [instance segmentation](#instance-segmentation) · [pixel classification](#pixel-classification) · [tissue detection](#tissue-detection)

### transcript-based segmentation

Defining cell boundaries from the positions and gene identities of detected transcripts, optionally combined with a nucleus segmentation (e.g. Baysor, Proseg).

**Related:** [cell segmentation](#cell-segmentation) · [transcript assignment](#transcript-assignment) · [segmentation-free analysis](#segmentation-free-analysis)

### segmentation-free analysis

Analysis of transcript or pixel data without cell boundaries, e.g. based on the gene expression in the neighborhood of each transcript or pixel.

*Also in: Downstream analysis*

**Related:** [transcript-based segmentation](#transcript-based-segmentation) · [binning](#binning) · [spatial domain](#spatial-domain)

### label expansion

Growing each segmented nucleus outward by a fixed distance, without overlapping its neighbors, to approximate the whole cell.

**Related:** [nucleus segmentation](#nucleus-segmentation) · [segmentation post-processing](#segmentation-post-processing) · [Voronoi tessellation](#voronoi-tessellation)

### segmentation post-processing

Cleaning up a segmentation, e.g. removing objects that are too small or too large, matching nucleus and cell labels, expanding labels, and merging labels split across tile borders.

**Related:** [label expansion](#label-expansion) · [tiled segmentation](#tiled-segmentation) · [segmentation quality control](#segmentation-quality-control)

### tiled segmentation

Segmenting a large image tile by tile, with overlap between tiles, and merging the results so that objects on tile borders are segmented once and consistently.

**Related:** [tiling](#tiling) · [tile overlap](#tile-overlap) · [segmentation post-processing](#segmentation-post-processing)

### segmentation quality control

Checking a segmentation for errors such as over- and under-segmentation, with metrics such as cell size, tissue coverage or the fraction of transcripts inside cells, and by visual inspection. With ground truth, accuracy is measured by matching objects, e.g. as the F1 score at an intersection-over-union (IoU) threshold.

**Related:** [segmentation](#segmentation) · [transcript assignment](#transcript-assignment) · [ground truth](#ground-truth) · [quality control](#quality-control)

### Voronoi tessellation

Dividing an image into regions so that each pixel belongs to its nearest seed point, e.g. the nearest nucleus; a simple way to approximate cell boundaries.

**Related:** [label expansion](#label-expansion) · [cell segmentation](#cell-segmentation) · [spatial graph](#spatial-graph)

### rasterization / vectorization

Converting between vector geometries (points, polygons) and raster images (pixels, label images): rasterization draws geometries onto a pixel grid, vectorization traces pixel regions into polygons.

*Also in: Data types*

**Related:** [label image/mask](#label-imagemask) · [polygons](#polygons) · [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables)

### image registration

Finding the transformation that maps one image or dataset onto another so the same structures overlap, e.g. across imaging cycles, sections or modalities. Also called alignment, especially for consecutive sections in spatial transcriptomics. The transformation maps the moving image's coordinate system onto the fixed image's, so it also applies to the masks, transcripts and cell outlines in that coordinate system. To register transcripts or shapes with an image directly, landmarks are placed on them, or they are first rasterized, e.g. into a transcript density image.

**Related:** [fixed / moving image](#fixed--moving-image) · [rigid / affine / non-rigid transformation](#rigid--affine--non-rigid-transformation) · [landmark-based registration](#landmark-based-registration) · [intensity-based registration](#intensity-based-registration) · [cross-modality registration](#cross-modality-registration) · [reference channel](#reference-channel) · [coordinate transformation](#coordinate-transformation) · [warping (resampling)](#warping-resampling) · [registration quality control](#registration-quality-control) · [rasterization / vectorization](#rasterization--vectorization)

### fixed / moving image

In registration, the image that stays in place (fixed, also reference or target) and the image that is transformed onto it (moving, also source). The registration maps the moving image's coordinate system (the source) onto the fixed image's (the target), so it applies to every element placed in the source.

**Related:** [image registration](#image-registration) · [coordinate system](#coordinate-system) · [landmark-based registration](#landmark-based-registration)

### rigid / affine / non-rigid transformation

Classes of transformations used in registration: a translation only shifts; rigid also allows rotation; similarity also allows uniform scaling; affine also allows scaling per axis and shearing; and non-rigid allows local deformations, e.g. a thin-plate spline.

**Related:** [image registration](#image-registration) · [coordinate transformation](#coordinate-transformation) · [thin-plate spline (TPS)](#thin-plate-spline-tps)

### thin-plate spline (TPS)

A non-rigid transformation fitted to landmark pairs: an affine part plus a smooth bending part. It passes exactly through every landmark, or close to them when smoothed, and extrapolates linearly outside the area the landmarks cover.

**Related:** [rigid / affine / non-rigid transformation](#rigid--affine--non-rigid-transformation) · [landmark-based registration](#landmark-based-registration) · [displacement field](#displacement-field) · [warping (resampling)](#warping-resampling)

### displacement field

An image that stores, for each pixel, the vector by which that position moves; the general way to store a non-rigid transformation, e.g. one computed from a thin-plate spline.

**Related:** [thin-plate spline (TPS)](#thin-plate-spline-tps) · [warping (resampling)](#warping-resampling) · [coordinate transformation](#coordinate-transformation)

### landmark-based registration

Registration that computes the transformation from landmark pairs: matching points identified in both images, by hand or automatically, e.g. in BigWarp in Fiji. A coarse pre-alignment, such as a flip or a 90° rotation for a slide scanned in another orientation, often comes first.

**Related:** [image registration](#image-registration) · [cross-modality registration](#cross-modality-registration) · [intensity-based registration](#intensity-based-registration) · [thin-plate spline (TPS)](#thin-plate-spline-tps) · [fixed / moving image](#fixed--moving-image)

### intensity-based registration

Registration that finds the transformation by optimizing how well the pixel intensities of the two images match, e.g. cross-correlation for the same stain or mutual information across modalities (e.g. elastix); the usual method for registering imaging cycles.

**Related:** [image registration](#image-registration) · [landmark-based registration](#landmark-based-registration) · [reference channel](#reference-channel)

### cross-modality registration

Registration of images from different modalities, e.g. H&E with immunofluorescence or protein with RNA images, in which the same structures look different.

**Related:** [image registration](#image-registration) · [spatial multi-omics](#spatial-multi-omics) · [multimodal integration](#multimodal-integration) · [H&E image](#he-image)

### warping (resampling)

Applying a transformation to the data itself rather than storing it as metadata. Images and masks are resampled on a new pixel grid, each output pixel taken from the source through the inverse transformation; masks use nearest-neighbor interpolation, so cell IDs are kept. Points and polygon vertices are moved with the forward transformation. Needed for non-rigid transformations; an affine one can be stored as metadata instead.

**Related:** [coordinate transformation](#coordinate-transformation) · [displacement field](#displacement-field) · [thin-plate spline (TPS)](#thin-plate-spline-tps) · [label image/mask](#label-imagemask)

### registration quality control

Checking a registration: the error on the landmarks used for the fit (the residual); the leave-one-out or target registration error on landmarks not used for it, which shows the real accuracy; a check that a non-rigid transformation does not fold, i.e. that its Jacobian determinant stays above 0; how much of the tissue the landmarks cover; and overlays such as a checkerboard of both images.

**Related:** [image registration](#image-registration) · [landmark-based registration](#landmark-based-registration) · [thin-plate spline (TPS)](#thin-plate-spline-tps) · [quality control](#quality-control)

### 3D reconstruction

Building a 3D representation of a tissue from serial 2D sections or z-stacks by registering them and stacking them in one coordinate system.

**Related:** [serial sections](#serial-sections) · [z-stack](#z-stack) · [image registration](#image-registration) · [object tracking](#object-tracking)

### object detection

Locating objects in an image, usually with a bounding box or center point, without necessarily outlining their exact shape.

**Related:** [bounding box](#bounding-box) · [spot detection](#spot-detection) · [segmentation](#segmentation) · [object tracking](#object-tracking)

### object tracking

Following the same objects, e.g. cells, over time in time-lapse images. Fixed tissue has no time axis, but the same matching of objects can link 2D segmentations across z-planes or serial sections into 3D objects.

**Related:** [object detection](#object-detection) · [z-stack](#z-stack) · [3D reconstruction](#3d-reconstruction)

### feature extraction

Computing numeric descriptors per object or region, e.g. marker intensities, shape measures or learned embeddings, for downstream analysis.

**Related:** [marker intensity quantification](#marker-intensity-quantification) · [morphological features](#morphological-features) · [deep features / embeddings](#deep-features--embeddings) · [feature matrix](#feature-matrix)

### marker intensity quantification

Computing the level of each marker per cell, such as the mean or total intensity of each channel within each segmented cell, from a multiplexed image and a segmentation.

**Related:** [feature matrix](#feature-matrix) · [marker](#marker) · [cell segmentation](#cell-segmentation) · [lateral spillover](#lateral-spillover)

### lateral spillover

Signal from one cell that is attributed to a neighboring cell, because the cells touch or overlap within the depth of the section, the segmentation is imperfect or the signal is blurred. It creates false co-expression, e.g. a T cell that seems to express an epithelial marker. In imaging-based transcriptomics, the same problem appears as transcripts assigned to the wrong cell.

**Related:** [marker intensity quantification](#marker-intensity-quantification) · [segmentation quality control](#segmentation-quality-control) · [marker positivity](#marker-positivity) · [transcript assignment](#transcript-assignment)

### morphological features

Shape and size measures of segmented objects, such as area, perimeter, eccentricity and solidity.

**Related:** [feature extraction](#feature-extraction) · [label image/mask](#label-imagemask) · [feature matrix](#feature-matrix)

### deep features / embeddings

Numeric vectors that a neural network computes for a cell, spot or region, capturing its main patterns in a few dimensions. They can come from the image (e.g. a patch around each cell), from the expression profile (e.g. scVI, or single-cell foundation models such as scGPT or Nicheformer), or from both, optionally including the cell's spatial neighbors; used for clustering, classification, label transfer and integration.

*Also in: Downstream analysis*

**Related:** [feature extraction](#feature-extraction) · [neural network](#neural-network) · [foundation model](#foundation-model) · [clustering](#clustering) · [dimensionality reduction](#dimensionality-reduction)

### pixel classification

Assigning each pixel a class, e.g. tissue, background or a structure, with a classifier trained on a few pixels labelled by the user, as in ilastik.

**Related:** [semantic segmentation](#semantic-segmentation) · [pixel clustering](#pixel-clustering) · [ground truth](#ground-truth) · [probability map](#probability-map)

### probability map

An image that gives, for each pixel, the probability that it belongs to a class such as nucleus, membrane or background; produced by pixel classification and often used as input for segmentation.

**Related:** [pixel classification](#pixel-classification) · [semantic segmentation](#semantic-segmentation) · [segmentation](#segmentation)

### pixel clustering

Grouping pixels by their marker profiles without labels, to find recurring signal patterns in multiplexed images; usually with a self-organizing map such as FlowSOM followed by metaclustering, as in Pixie or Harpy.

**Related:** [pixel classification](#pixel-classification) · [clustering](#clustering) · [multiplexed imaging](#multiplexed-imaging)

### object classification

Assigning each segmented object a class with a classifier trained on the features of a few objects labelled by hand.

*Also in: Downstream analysis*

**Related:** [cell typing](#cell-typing) · [feature matrix](#feature-matrix) · [ground truth](#ground-truth)

### ground truth

Reference data taken to be correct, usually manual annotations, used to train models and to evaluate results.

**Related:** [annotations](#annotations) · [fine-tuning](#fine-tuning) · [benchmarking](#benchmarking)

### spot detection

Finding the positions of small, bright, diffraction-limited spots in an image, such as single RNA molecules or amplification products.

**Related:** [spot decoding](#spot-decoding) · [single-molecule FISH (smFISH)](#single-molecule-fish-smfish) · [maximum intensity projection](#maximum-intensity-projection) · [image deconvolution](#image-deconvolution) · [spot](#spot)

### spot decoding

Determining which gene each detected spot belongs to, by matching its signals across rounds and channels to the codebook.

**Related:** [spot detection](#spot-detection) · [codebook](#codebook) · [quality score](#quality-score) · [transcript](#transcript)

### transcript

In imaging-based transcriptomics, one detected RNA molecule, with its gene identity, its position and often a quality score.

*Also in: Data types*

**Related:** [transcript table](#transcript-table) · [spot decoding](#spot-decoding) · [transcript assignment](#transcript-assignment)

### quality score

A value per transcript that expresses how confident its decoding is (e.g. a Phred-scaled QV), used to filter out unreliable detections.

**Related:** [spot decoding](#spot-decoding) · [transcript](#transcript) · [false discovery rate](#false-discovery-rate)

### false discovery rate

The expected fraction of false detections among the reported ones, e.g. estimated from blank codewords or negative control probes. In statistical testing (e.g. differential expression, spatially variable genes, neighborhood enrichment), the term means the expected fraction of false positives among significant results, controlled e.g. with the Benjamini-Hochberg procedure.

*Also in: Downstream analysis*

**Related:** [blank codeword](#blank-codeword) · [negative control probe](#negative-control-probe) · [quality score](#quality-score) · [transcript quality control](#transcript-quality-control)

### transcript quality control

Checking how reliable the detected transcripts are, mainly against the background measured by negative control probes: per gene (is it detected above background?), per field of view and per sample. Where the platform gives quality scores, also removing low-quality detections and estimating the false discovery rate. Removing low-quality cells is part of cell-level quality control.

**Related:** [negative control probe](#negative-control-probe) · [background](#background) · [quality score](#quality-score) · [false discovery rate](#false-discovery-rate) · [blank codeword](#blank-codeword) · [quality control](#quality-control)

### transcript assignment

Linking each detected transcript to the cell it lies in, or to none, using a segmentation, to build a count matrix.

**Related:** [transcript](#transcript) · [cell segmentation](#cell-segmentation) · [transcript-based segmentation](#transcript-based-segmentation) · [count matrix](#count-matrix)

### transcript density

The number of transcripts per unit area or per cell, used to judge data quality and crowding and to find tissue regions.

**Related:** [transcript](#transcript) · [optical crowding](#optical-crowding) · [binning](#binning)

### binning

Aggregating transcripts or spots on a regular grid of square bins, giving a count matrix per bin instead of per cell.

*Also in: Downstream analysis*

**Related:** [count matrix](#count-matrix) · [segmentation-free analysis](#segmentation-free-analysis) · [sequencing-based spatial transcriptomics](#sequencing-based-spatial-transcriptomics)

### interactive visualization

Exploring images, segmentations, transcripts and tables in a viewer that supports zooming, panning and selection, e.g. napari or Vitessce.

*Also in: Downstream analysis*

**Related:** [multiscale image (image pyramid)](#multiscale-image-image-pyramid) · [annotations](#annotations) · [SpatialData](#spatialdata)

## Downstream analysis

### cell typing

Assigning a cell type, and often a cell state, to each cell based on its measured gene or protein profile; in spatial proteomics usually called cell phenotyping.

**Related:** [clustering](#clustering) · [marker gene](#marker-gene) · [gating](#gating) · [label transfer](#label-transfer) · [object classification](#object-classification)

### gating

Classifying cells by setting thresholds on one or two markers at a time, as in flow cytometry, to call them positive or negative and define phenotypes. Gates can also be set automatically, e.g. with Gaussian mixture models.

**Related:** [marker positivity](#marker-positivity) · [cell typing](#cell-typing) · [arcsinh transformation](#arcsinh-transformation)

### marker positivity

Whether a cell counts as positive for a marker, i.e. above a threshold that separates true expression from background. The threshold is set by hand (gating) or automatically, e.g. with a two-component Gaussian mixture model per marker.

**Related:** [gating](#gating) · [marker](#marker) · [lateral spillover](#lateral-spillover)

### clustering

Grouping cells, pixels or spots with similar profiles without predefined labels, e.g. with Leiden, k-means or FlowSOM.

**Related:** [cell typing](#cell-typing) · [dimensionality reduction](#dimensionality-reduction) · [pixel clustering](#pixel-clustering) · [cellular neighborhood](#cellular-neighborhood)

### spatial domain

A larger, usually contiguous tissue region with a consistent expression profile or cell composition, e.g. a cortical layer or the tumor stroma; usually found from expression with spatial smoothing, without cell typing first.

**Related:** [niche](#niche) · [cellular neighborhood](#cellular-neighborhood) · [segmentation-free analysis](#segmentation-free-analysis)

### niche

The local environment of a cell: the cell types and signals around it. The term is also used for a recurring type of local environment, which this glossary calls a cellular neighborhood.

**Related:** [cellular neighborhood](#cellular-neighborhood) · [spatial domain](#spatial-domain) · [spatial graph](#spatial-graph)

### cellular neighborhood

A recurring type of local environment: a group of cells whose surroundings have a similar cell type composition, found by clustering, for each cell, the cell types of its nearest spatial neighbors; requires cell typing first.

**Related:** [niche](#niche) · [spatial graph](#spatial-graph) · [clustering](#clustering)

### co-localization

Whether two signals, molecules or cell types occur at the same place more often than expected by chance; at pixel level, also the overlap of two markers.

**Related:** [co-occurrence](#co-occurrence) · [neighborhood enrichment](#neighborhood-enrichment) · [subcellular localization](#subcellular-localization)

### subcellular localization

Where in the cell a molecule is found, e.g. in the nucleus, in the cytoplasm or near the membrane.

**Related:** [co-localization](#co-localization) · [transcript](#transcript) · [resolution levels (multicellular, single-cell, subcellular)](#resolution-levels-multicellular-single-cell-subcellular)

### marker gene

A gene whose expression is characteristic of a cell type or state, used to identify it.

**Related:** [marker](#marker) · [cell typing](#cell-typing) · [differential expression](#differential-expression)

### label transfer

Assigning labels, e.g. cell types, to spatial data by mapping them from an annotated reference dataset such as a single-cell RNA-seq atlas.

**Related:** [reference dataset](#reference-dataset) · [cell typing](#cell-typing) · [integration](#integration)

### reference dataset

An annotated dataset, often single-cell RNA-seq, used to interpret or label new data.

**Related:** [label transfer](#label-transfer) · [cell typing](#cell-typing) · [cell type deconvolution](#cell-type-deconvolution) · [gene imputation](#gene-imputation)

### cell type deconvolution

Estimating the mix of cell types in each multicellular spot or bin of sequencing-based data, usually with a single-cell reference dataset (e.g. RCTD, cell2location); not needed for imaging data with single-cell resolution. Not to be confused with image deconvolution.

**Related:** [sequencing-based spatial transcriptomics](#sequencing-based-spatial-transcriptomics) · [spot](#spot) · [reference dataset](#reference-dataset) · [label transfer](#label-transfer) · [image deconvolution](#image-deconvolution)

### gene imputation

Predicting the expression of genes that a targeted panel did not measure, by mapping the spatial data to a single-cell reference dataset (e.g. Tangram, gimVI); the predictions carry uncertainty and do not replace measurements.

**Related:** [reference dataset](#reference-dataset) · [label transfer](#label-transfer) · [gene panel](#gene-panel)

### normalization

Adjusting measured values so they can be compared between cells and samples, e.g. correcting for cell size, total counts or staining intensity.

**Related:** [intensity normalization](#intensity-normalization) · [log transformation](#log-transformation) · [arcsinh transformation](#arcsinh-transformation) · [batch correction](#batch-correction)

### arcsinh transformation

A transformation, usually with a cofactor, that compresses high intensities and is close to linear near zero; standard for cytometry and multiplexed protein intensities.

**Related:** [normalization](#normalization) · [log transformation](#log-transformation) · [gating](#gating)

### log transformation

Taking the logarithm of values, usually log(1 + x) for counts, to reduce the skew of count or intensity distributions.

**Related:** [normalization](#normalization) · [arcsinh transformation](#arcsinh-transformation) · [count matrix](#count-matrix)

### dimensionality reduction

Representing high-dimensional profiles with fewer dimensions that keep the main structure, e.g. PCA for analysis or UMAP for visualization.

**Related:** [clustering](#clustering) · [deep features / embeddings](#deep-features--embeddings) · [batch correction](#batch-correction)

### spatial graph

A graph that connects each cell to its spatial neighbors, e.g. its k nearest neighbors, all cells within a radius, or its neighbors in a Delaunay triangulation.

**Related:** [centroid](#centroid) · [Voronoi tessellation](#voronoi-tessellation) · [neighborhood enrichment](#neighborhood-enrichment) · [cellular neighborhood](#cellular-neighborhood)

### neighborhood enrichment

Testing whether cells of two types are neighbors more or less often than expected by chance, by comparison with random permutations of the cell labels.

**Related:** [spatial graph](#spatial-graph) · [co-occurrence](#co-occurrence) · [co-localization](#co-localization)

### co-occurrence

How often two cell types or genes are found together within a given distance, often reported as a function of distance.

**Related:** [co-localization](#co-localization) · [neighborhood enrichment](#neighborhood-enrichment) · [Ripley's K / L function](#ripleys-k--l-function)

### Ripley's K / L function

Statistics that compare the number of points within a distance r of each point with the number expected under complete spatial randomness, to detect clustering or dispersion at different scales; L is a variance-stabilized form of K.

**Related:** [co-occurrence](#co-occurrence) · [spatial autocorrelation](#spatial-autocorrelation)

### spatial autocorrelation

The degree to which values at nearby locations are more similar, or more different, than expected by chance, measured e.g. with Moran's I or Geary's C.

**Related:** [spatially variable genes](#spatially-variable-genes) · [Ripley's K / L function](#ripleys-k--l-function)

### spatially variable genes

Genes whose expression shows a non-random spatial pattern across the tissue.

**Related:** [spatial autocorrelation](#spatial-autocorrelation) · [spatial domain](#spatial-domain) · [marker gene](#marker-gene)

### cell-cell communication

Signaling between cells, e.g. through ligands and receptors, inferred in spatial data from the expression of interacting genes in neighboring cells.

**Related:** [ligand-receptor analysis](#ligand-receptor-analysis) · [neighborhood enrichment](#neighborhood-enrichment) · [niche](#niche)

### ligand-receptor analysis

Inferring possible cell-cell communication by testing whether a ligand and its receptor are expressed in neighboring or co-localized cell types, using a database of known pairs.

**Related:** [cell-cell communication](#cell-cell-communication) · [spatial graph](#spatial-graph)

### distance-based analysis

Analysis of distances between cells or to structures, e.g. how far immune cells are from the tumor border or from blood vessels.

**Related:** [spatial graph](#spatial-graph) · [region of interest](#region-of-interest) · [co-localization](#co-localization)

### integration

Combining datasets from different samples, batches or modalities into a common representation for joint analysis.

**Related:** [batch correction](#batch-correction) · [multimodal integration](#multimodal-integration) · [label transfer](#label-transfer)

### batch effect

Technical differences between groups of samples processed at different times, on different slides or in different runs, which can hide or mimic biological differences.

**Related:** [batch correction](#batch-correction) · [multi-sample analysis](#multi-sample-analysis) · [biological replicate vs technical replicate](#biological-replicate-vs-technical-replicate)

### batch correction

Removing batch effects from data while keeping biological variation, e.g. with Harmony or scVI.

**Related:** [batch effect](#batch-effect) · [integration](#integration) · [normalization](#normalization)

### multimodal integration

Combining data from different modalities, e.g. RNA, protein and morphology, measured on the same or adjacent sections, into one joint analysis.

**Related:** [integration](#integration) · [spatial multi-omics](#spatial-multi-omics) · [cross-modality registration](#cross-modality-registration)

### differential expression

Testing which genes or proteins differ in level between groups of cells, such as cell types, regions or conditions.

**Related:** [differential abundance](#differential-abundance) · [marker gene](#marker-gene) · [multi-sample analysis](#multi-sample-analysis) · [pseudobulk](#pseudobulk)

### differential abundance

Testing whether the proportion of a cell type or cell state differs between conditions or regions.

**Related:** [differential expression](#differential-expression) · [cell typing](#cell-typing) · [multi-sample analysis](#multi-sample-analysis) · [pseudobulk](#pseudobulk)

### pseudobulk

Summing or averaging counts per sample, and often per cell type, so that samples rather than cells are the units in statistical tests between conditions; this avoids treating cells from one sample as independent replicates.

**Related:** [differential expression](#differential-expression) · [differential abundance](#differential-abundance) · [multi-sample analysis](#multi-sample-analysis) · [biological replicate vs technical replicate](#biological-replicate-vs-technical-replicate)

### multi-sample analysis

Analysis across several samples, e.g. patients or conditions, that accounts for variation between samples, as opposed to analyzing a single section.

**Related:** [batch effect](#batch-effect) · [differential abundance](#differential-abundance) · [biological replicate vs technical replicate](#biological-replicate-vs-technical-replicate)

## Data types

### count matrix

A table with one row per cell, spot or bin and one column per gene, holding the number of transcripts detected; the main input for downstream analysis of transcriptomics data.

**Related:** [transcript assignment](#transcript-assignment) · [feature matrix](#feature-matrix) · [AnnData](#anndata) · [normalization](#normalization)

### feature matrix

A table with one row per cell or other object and one column per feature, e.g. mean marker intensities, shape measures or embeddings.

*Also in: Downstream analysis*

**Related:** [count matrix](#count-matrix) · [marker intensity quantification](#marker-intensity-quantification) · [morphological features](#morphological-features) · [AnnData](#anndata)

### spatial coordinates

The position of a cell, transcript or other object in the sample, in pixels or physical units within a coordinate system.

**Related:** [centroid](#centroid) · [coordinate system](#coordinate-system) · [transcript table](#transcript-table)

### centroid

The center point of a segmented object, often used as the position of a cell in spatial analysis.

**Related:** [spatial coordinates](#spatial-coordinates) · [label image/mask](#label-imagemask) · [spatial graph](#spatial-graph)

### label image/mask

An image in which each pixel holds an integer identifying the object it belongs to (0 for background), used to store segmentation results; a binary mask only separates foreground from background.

**Related:** [segmentation](#segmentation) · [polygons](#polygons) · [rasterization / vectorization](#rasterization--vectorization) · [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables)

### polygons

Vector outlines of objects such as cells or regions, stored as lists of vertex coordinates instead of pixels.

**Related:** [label image/mask](#label-imagemask) · [rasterization / vectorization](#rasterization--vectorization) · [GeoDataFrame](#geodataframe) · [GeoJSON](#geojson)

### bounding box

The smallest rectangle, or box in 3D, that contains an object or region, used for cropping and spatial queries.

**Related:** [object detection](#object-detection) · [region of interest](#region-of-interest) · [polygons](#polygons)

### annotations

Labels added to the data by people or algorithms, such as cell types, regions or quality flags.

**Related:** [ground truth](#ground-truth) · [region of interest](#region-of-interest) · [cell typing](#cell-typing)

### metadata

Information that describes the data, such as pixel size, channel names, acquisition settings, sample information and processing steps.

**Related:** [pixel size](#pixel-size) · [coordinate system](#coordinate-system) · [OME-TIFF](#ome-tiff) · [reproducibility](#reproducibility) · [MITI](#miti)

### AnnData

A Python data structure for annotated matrices: a cells × features matrix with tables annotating the cells and the features; the standard table format of the scverse ecosystem, saved as h5ad or Zarr.

**Related:** [AnnData components (X, obs, var, obsm, obsp, layers, uns)](#anndata-components-x-obs-var-obsm-obsp-layers-uns) · [h5ad](#h5ad) · [count matrix](#count-matrix) · [SpatialData](#spatialdata)

### AnnData components (X, obs, var, obsm, obsp, layers, uns)

The parts of an AnnData object: X holds the main matrix, obs and var annotate cells and features, obsm holds per-cell arrays such as coordinates or embeddings, obsp holds cell × cell matrices such as the spatial graph, layers holds alternative matrices, and uns holds unstructured metadata.

**Related:** [AnnData](#anndata) · [feature matrix](#feature-matrix) · [region key / instance key](#region-key--instance-key)

### SpatialData

A Python framework and Zarr-based file format from scverse that stores the images, labels, points, shapes and tables of a spatial omics dataset together, with their coordinate systems.

**Related:** [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables) · [coordinate system](#coordinate-system) · [AnnData](#anndata) · [OME-Zarr](#ome-zarr)

### SpatialData elements (images, labels, points, shapes, tables)

The building blocks of a SpatialData object: images (raster images), labels (segmentation masks), points (e.g. transcripts), shapes (polygons and circles) and tables (AnnData annotating the other elements).

**Related:** [SpatialData](#spatialdata) · [label image/mask](#label-imagemask) · [transcript table](#transcript-table) · [polygons](#polygons)

### coordinate system

A named reference frame, with axes and units, in which elements are placed so that the images, masks and points of a sample can be overlaid.

**Related:** [coordinate transformation](#coordinate-transformation) · [spatial coordinates](#spatial-coordinates) · [SpatialData](#spatialdata)

### coordinate transformation

A mapping between coordinate systems, e.g. a scaling, translation, rotation or affine transformation, that places an element in a coordinate system, from its intrinsic coordinates (pixels for images and masks). It is stored as metadata, so the data itself does not change, unlike in warping; in SpatialData these transformations are always affine.

*Also in: Image analysis*

**Related:** [coordinate system](#coordinate-system) · [rigid / affine / non-rigid transformation](#rigid--affine--non-rigid-transformation) · [image registration](#image-registration) · [warping (resampling)](#warping-resampling)

### region key / instance key

The columns of a SpatialData table that link each row to an element, e.g. a labels layer (region key), and to an object in it, e.g. a cell label (instance key).

**Related:** [AnnData components (X, obs, var, obsm, obsp, layers, uns)](#anndata-components-x-obs-var-obsm-obsp-layers-uns) · [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables) · [label image/mask](#label-imagemask)

### multiscale image (image pyramid)

An image stored at several resolutions, from full resolution down to small overviews, so viewers and algorithms read only the level they need.

**Related:** [pyramid generation](#pyramid-generation) · [OME-Zarr](#ome-zarr) · [interactive visualization](#interactive-visualization)

### transcript table

A table with one row per detected transcript, holding at least its coordinates and gene, often with a quality score, z-plane and cell assignment.

**Related:** [transcript](#transcript) · [Parquet](#parquet) · [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables)

### OME-TIFF

A TIFF-based image format with OME-XML metadata such as pixel size and channel names, widely used for microscopy images, including multiscale whole-slide images.

**Related:** [OME-Zarr](#ome-zarr) · [metadata](#metadata) · [vendor file formats (e.g. MCD, QPTIFF, CZI)](#vendor-file-formats-eg-mcd-qptiff-czi)

### OME-Zarr

The community specification of the Open Microscopy Environment for storing large, multiscale bioimaging data in Zarr, formerly called OME-NGFF (Next-Generation File Format); the format of images and labels in SpatialData.

**Related:** [Zarr](#zarr) · [multiscale image (image pyramid)](#multiscale-image-image-pyramid) · [SpatialData](#spatialdata) · [FAIR principles](#fair-principles)

### h5ad

The HDF5-based file format for AnnData objects.

**Related:** [AnnData](#anndata) · [Zarr](#zarr)

### Zarr

A format for chunked, compressed N-dimensional arrays stored as many small files or objects, or grouped into shards, which allows parallel and partial reading and writing, also from cloud storage.

**Related:** [chunk](#chunk) · [shard](#shard) · [OME-Zarr](#ome-zarr) · [lazy loading](#lazy-loading)

### chunk

A block of a large array that is stored and processed as one unit, so data larger than memory can be read and computed piece by piece.

**Related:** [Zarr](#zarr) · [Dask](#dask) · [tiling](#tiling) · [shard](#shard)

### shard

A single file or storage object that holds several chunks of a Zarr array, introduced in Zarr version 3. Chunks can still be read one at a time, but a shard is written as a whole, so parallel writers should align their blocks with shard boundaries. Sharding keeps the number of files low, which matters on HPC file systems and in cloud storage that handle millions of small files poorly.

**Related:** [chunk](#chunk) · [Zarr](#zarr) · [OME-Zarr](#ome-zarr) · [Dask](#dask)

### Parquet

A column-oriented file format for tables that is efficient for large tables such as transcript tables; used for points in SpatialData.

**Related:** [transcript table](#transcript-table) · [SpatialData](#spatialdata) · [GeoParquet](#geoparquet)

### GeoParquet

A specification for storing geometries such as polygons in Parquet, with each geometry in a binary column (well-known binary, WKB) and metadata such as the coordinate reference system; the format in which SpatialData saves shapes. For many cell outlines it is much smaller and faster to read than GeoJSON.

**Related:** [Parquet](#parquet) · [GeoDataFrame](#geodataframe) · [GeoJSON](#geojson) · [polygons](#polygons)

### GeoJSON

A JSON-based text format for geometries such as points and polygons with their properties, used e.g. to exchange annotations with QuPath.

**Related:** [polygons](#polygons) · [GeoDataFrame](#geodataframe) · [GeoParquet](#geoparquet)

### GeoDataFrame

A table from GeoPandas in which one column holds geometries such as points or polygons; used for shapes in SpatialData.

**Related:** [polygons](#polygons) · [GeoJSON](#geojson) · [GeoParquet](#geoparquet) · [SpatialData elements (images, labels, points, shapes, tables)](#spatialdata-elements-images-labels-points-shapes-tables)

### Dask

A Python library for parallel and out-of-core computing that splits arrays and tables into chunks and processes them lazily.

**Related:** [chunk](#chunk) · [lazy loading](#lazy-loading) · [out-of-core processing](#out-of-core-processing) · [Xarray](#xarray)

### Xarray

A Python library for labelled N-dimensional arrays with named dimensions and coordinates; SpatialData uses it for images and labels.

**Related:** [Dask](#dask) · [SpatialData](#spatialdata) · [multiscale image (image pyramid)](#multiscale-image-image-pyramid)

### vendor file formats (e.g. MCD, QPTIFF, CZI)

Proprietary or instrument-specific formats in which platforms write their raw data, which usually need conversion to open formats before analysis.

**Related:** [OME-TIFF](#ome-tiff) · [metadata](#metadata) · [SpatialData](#spatialdata)

### MITI

Minimum Information about highly Multiplexed Tissue Imaging: a reporting standard that lists the metadata to record for multiplexed tissue imaging, such as the antibodies, staining, imaging and processing steps, so data can be reused and compared.

**Related:** [metadata](#metadata) · [FAIR principles](#fair-principles) · [antibody panel](#antibody-panel)

### FAIR principles

Guidelines for making data Findable, Accessible, Interoperable and Reusable, e.g. through persistent identifiers, rich metadata, open formats and clear licenses.

**Related:** [metadata](#metadata) · [MITI](#miti) · [OME-Zarr](#ome-zarr)

## Computing and good practice

### deep learning

Machine learning with neural networks of many layers, which learn features directly from data such as images; used e.g. for segmentation, classification and denoising.

**Related:** [neural network](#neural-network) · [pretrained model](#pretrained-model) · [foundation model](#foundation-model)

### neural network

A model built from layers of connected units with learned weights, which maps inputs such as images to outputs such as masks or classes.

**Related:** [deep learning](#deep-learning) · [deep features / embeddings](#deep-features--embeddings)

### pretrained model

A model already trained on large datasets that can be used directly or fine-tuned, e.g. a generalist cell segmentation model.

**Related:** [fine-tuning](#fine-tuning) · [foundation model](#foundation-model) · [deep learning](#deep-learning)

### fine-tuning

Training a pretrained model further on a small set of annotated data from one's own images, to improve its results on them.

**Related:** [pretrained model](#pretrained-model) · [ground truth](#ground-truth)

### foundation model

A large model trained on very broad data, often without labels, whose representations can be adapted to many tasks (e.g. pathology or single-cell foundation models).

**Related:** [pretrained model](#pretrained-model) · [deep features / embeddings](#deep-features--embeddings)

### quality control

Checking the data at each step (images, segmentation, transcripts, cells) and removing or flagging low-quality parts before analysis.

**Related:** [artifact detection](#artifact-detection) · [segmentation quality control](#segmentation-quality-control) · [false discovery rate](#false-discovery-rate)

### benchmarking

Systematically comparing methods or technologies on the same data with agreed metrics, to find out which works best for a task.

**Related:** [ground truth](#ground-truth) · [reproducibility](#reproducibility)

### reproducibility

Whether the same results are obtained when an analysis is repeated on the same data with the same code. Getting consistent results on new data with the same protocol is often called replicability.

**Related:** [benchmarking](#benchmarking) · [metadata](#metadata) · [pipeline](#pipeline) · [container](#container)

### biological replicate vs technical replicate

Biological replicates are independent samples, e.g. different animals or patients, and capture biological variation; technical replicates are repeated measurements of the same sample and capture technical variation.

**Related:** [multi-sample analysis](#multi-sample-analysis) · [batch effect](#batch-effect) · [reproducibility](#reproducibility)

### pipeline

A fixed sequence of processing steps that turns raw data into results, usually automated and run end to end.

**Related:** [workflow](#workflow) · [reproducibility](#reproducibility) · [container](#container)

### workflow

The ordered steps of an analysis, possibly including manual and interactive steps; automated workflows are often run with a workflow manager such as Snakemake or Nextflow.

**Related:** [pipeline](#pipeline) · [reproducibility](#reproducibility)

### container

A packaged software environment, e.g. a Docker or Apptainer image, that contains an application and all its dependencies, so it runs the same on any machine.

**Related:** [reproducibility](#reproducibility) · [pipeline](#pipeline)

### lazy loading

Reading data from disk only when it is needed, instead of loading everything into memory at once.

**Related:** [out-of-core processing](#out-of-core-processing) · [Dask](#dask) · [Zarr](#zarr)

### out-of-core processing

Processing data larger than memory by reading and computing it in chunks from disk.

**Related:** [lazy loading](#lazy-loading) · [chunk](#chunk) · [Dask](#dask) · [tiling](#tiling)
