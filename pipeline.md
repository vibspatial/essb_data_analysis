# Analysis pipeline

Analysis tasks for spatial omics data, grouped into stages. The chart shows the stages in order, with the tasks of each; the sections below give the input, output and related tasks of every task. Terms are explained in the [glossary](glossary.md).

```mermaid
flowchart TB
    s1["<b>Data import</b><br/>• Data import and format conversion"]
    s2["<b>Image preprocessing</b><br/>• Image deconvolution<br/>• Z-projection and focus selection<br/>• Illumination correction<br/>• Image stitching<br/>• Cycle registration<br/>• Spectral unmixing<br/>• Spillover compensation<br/>• Background subtraction<br/>• Image denoising<br/>• Intensity normalization<br/>• Contrast enhancement"]
    s3["<b>Tissue and image QC</b><br/>• Tissue detection<br/>• TMA dearraying<br/>• Artifact detection<br/>• Image quality control"]
    s4["<b>Transcript processing</b><br/>• Spot detection<br/>• Spot decoding<br/>• Transcript quality control<br/>• Binning"]
    s5["<b>Segmentation</b><br/>• Pixel classification<br/>• Cell segmentation<br/>• Transcript-based segmentation<br/>• Segmentation post-processing<br/>• Transcript assignment<br/>• Segmentation quality control<br/>• Ground truth annotation<br/>• Model training and fine-tuning"]
    s6["<b>Quantification and features</b><br/>• Marker intensity quantification<br/>• Lateral spillover correction<br/>• Morphological feature extraction<br/>• Deep feature extraction<br/>• Pixel clustering"]
    s7["<b>Cell-level analysis</b><br/>• Cell-level quality control<br/>• Normalization and transformation<br/>• Batch correction<br/>• Same-modality integration<br/>• Dimensionality reduction<br/>• Clustering<br/>• Cell typing<br/>• Gating<br/>• Label transfer<br/>• Object classification"]
    s8["<b>Cross-modality and 3D registration</b><br/>• Cross-modality registration<br/>• Registration quality control<br/>• Applying a registration<br/>• 3D reconstruction"]
    s9["<b>Integration</b><br/>• Multimodal integration<br/>• Gene imputation"]
    s10["<b>Spatial analysis</b><br/>• Spatial graph construction<br/>• Neighborhood enrichment analysis<br/>• Niche identification<br/>• Spatial domain identification<br/>• Segmentation-free analysis<br/>• Spatially variable gene detection<br/>• Co-localization analysis<br/>• Distance-based analysis<br/>• Subcellular localization analysis<br/>• Cell-cell communication analysis<br/>• Differential analysis"]
    s11["<b>Visualization and annotation</b><br/><i>used at every stage</i><br/>• Pyramid generation<br/>• Region annotation<br/>• Interactive visualization"]
    s1 --> s2
    s2 --> s3
    s3 --> s4
    s3 --> s5
    s4 --> s5
    s4 --> s10
    s5 --> s6
    s5 --> s7
    s6 --> s7
    s3 --> s8
    s7 --> s9
    s8 --> s9
    s7 --> s10
    s9 --> s10
    s10 -.- s11
```

## Stages

1. [Data import](#data-import)
2. [Image preprocessing](#image-preprocessing)
3. [Tissue and image QC](#tissue-and-image-qc)
4. [Transcript processing](#transcript-processing)
5. [Segmentation](#segmentation)
6. [Quantification and features](#quantification-and-features)
7. [Cell-level analysis](#cell-level-analysis)
8. [Cross-modality and 3D registration](#cross-modality-and-3d-registration)
9. [Integration](#integration)
10. [Spatial analysis](#spatial-analysis)
11. [Visualization and annotation](#visualization-and-annotation)

## Data import

### Data import and format conversion

- **Input:** Raw instrument output: images, transcript tables, cell boundaries and metadata in vendor formats
- **Output:** Data in a standard format (e.g. SpatialData, OME-Zarr) with pixel size and coordinate systems
- **Related tasks:** [Pyramid generation](#pyramid-generation)

## Image preprocessing

### Image deconvolution

- **Input:** Raw image from the microscope, and the point spread function
- **Output:** Image with reduced blur and improved contrast
- **Related tasks:** [Spot detection](#spot-detection), [Z-projection and focus selection](#z-projection-and-focus-selection)

### Z-projection and focus selection

- **Input:** Z-stack of images
- **Output:** 2D image, e.g. a maximum intensity projection or the sharpest focal plane
- **Related tasks:** [Spot detection](#spot-detection), [Cell segmentation](#cell-segmentation), [3D reconstruction](#3d-reconstruction)

### Illumination correction

- **Input:** Image tiles with uneven illumination (vignetting), which would show as visible tile borders after stitching
- **Output:** Image tiles with even illumination
- **Related tasks:** [Image stitching](#image-stitching), [Background subtraction](#background-subtraction)

### Image stitching

- **Input:** Set of image tiles with information about their position
- **Output:** Stitched image from image tiles
- **Related tasks:** [Illumination correction](#illumination-correction), [Cycle registration](#cycle-registration)

### Cycle registration

- **Input:** Images of the same section from different imaging cycles, each with a reference channel (e.g. the nuclear stain)
- **Output:** Transformation of each cycle into a common coordinate system, optionally applied to give registered images
- **Related tasks:** [Image stitching](#image-stitching), [Background subtraction](#background-subtraction), [Cross-modality registration](#cross-modality-registration), [Registration quality control](#registration-quality-control)

### Spectral unmixing

- **Input:** Multispectral image, with reference spectra of each fluorophore and of autofluorescence
- **Output:** One channel per fluorophore, with autofluorescence separated into its own channel
- **Related tasks:** [Background subtraction](#background-subtraction), [Spillover compensation](#spillover-compensation)

### Spillover compensation

- **Input:** Mass cytometry image (IMC, MIBI) with signal spilling between mass channels, and a spillover matrix
- **Output:** Image with channel spillover removed
- **Related tasks:** [Image denoising](#image-denoising), [Spectral unmixing](#spectral-unmixing)

### Background subtraction

- **Input:** Image with marker channels, optionally with background or blank imaging cycles
- **Output:** Image with background and autofluorescence signal removed
- **Related tasks:** [Illumination correction](#illumination-correction), [Cycle registration](#cycle-registration), [Spectral unmixing](#spectral-unmixing), [Image denoising](#image-denoising)

### Image denoising

- **Input:** Noisy image, e.g. IMC or MIBI images with hot pixels and shot noise
- **Output:** Denoised image
- **Related tasks:** [Background subtraction](#background-subtraction), [Spillover compensation](#spillover-compensation)

### Intensity normalization

- **Input:** Image
- **Output:** Image with intensities rescaled per channel, e.g. by percentile clipping, so channels, cycles and images can be compared
- **Related tasks:** [Contrast enhancement](#contrast-enhancement), [Pixel clustering](#pixel-clustering), [Cell segmentation](#cell-segmentation)

### Contrast enhancement

- **Input:** Image
- **Output:** Image with enhanced local contrast, e.g. with CLAHE, for viewing or segmentation; quantification uses the image without contrast enhancement
- **Related tasks:** [Intensity normalization](#intensity-normalization), [Cell segmentation](#cell-segmentation), [Interactive visualization](#interactive-visualization)

## Tissue and image QC

### Tissue detection

- **Input:** Whole-slide image
- **Output:** Tissue mask separating tissue from background
- **Related tasks:** [TMA dearraying](#tma-dearraying), [Artifact detection](#artifact-detection)

### TMA dearraying

- **Input:** Image of a tissue microarray
- **Output:** Position and identifier of each core, optionally one image per core
- **Related tasks:** [Tissue detection](#tissue-detection)

### Artifact detection

- **Input:** Image
- **Output:** Mask of tissue folds, tears, bubbles, debris and out-of-focus regions
- **Related tasks:** [Tissue detection](#tissue-detection), [Image quality control](#image-quality-control)

### Image quality control

- **Input:** Images per channel and imaging cycle, with acquisition metadata
- **Output:** Report of signal-to-noise ratio, saturation, focus and staining quality per marker, and of tissue loss or detachment across imaging cycles
- **Related tasks:** [Artifact detection](#artifact-detection), [Background subtraction](#background-subtraction)

## Transcript processing

For commercial platforms such as Xenium, MERSCOPE and CosMx, spot detection and decoding, and usually a first filtering, run in the vendor software, which delivers a transcript table with quality scores.

### Spot detection

- **Input:** Images per imaging cycle and channel
- **Output:** Spot coordinates with intensities
- **Related tasks:** [Spot decoding](#spot-decoding), [Image deconvolution](#image-deconvolution)

### Spot decoding

- **Input:** Spot intensities across imaging cycles and channels, and a codebook
- **Output:** Transcript table with gene identity, coordinates and a quality score
- **Related tasks:** [Spot detection](#spot-detection), [Transcript quality control](#transcript-quality-control)

### Transcript quality control

- **Input:** Transcript table, or the counts per cell after transcript assignment, with negative control probes and, depending on the platform, blank codewords and quality scores
- **Output:** Background level estimated from the negative control probes, with outlier probes left out; per gene and per field of view, the signal relative to that background, with genes and fields of view near background flagged; optionally a filtered transcript table and an estimate of the false discovery rate
- **Related tasks:** [Spot decoding](#spot-decoding), [Transcript assignment](#transcript-assignment), [Cell-level quality control](#cell-level-quality-control)

### Binning

- **Input:** Transcript table
- **Output:** Count matrix per spatial bin on a regular grid
- **Related tasks:** [Segmentation-free analysis](#segmentation-free-analysis)

## Segmentation

### Pixel classification

- **Input:** Image with a few manually labelled pixels
- **Output:** Probability map per class, e.g. tissue, background or a structure of interest
- **Related tasks:** [Pixel clustering](#pixel-clustering), [Cell segmentation](#cell-segmentation), [Tissue detection](#tissue-detection)

### Cell segmentation

- **Input:** Image with marker channel(s) for cell nuclei or cytoplasm
- **Output:** Outlines of segmented cells/nuclei in the form of label image/mask or polygons
- **Related tasks:** [Transcript-based segmentation](#transcript-based-segmentation), [Segmentation post-processing](#segmentation-post-processing), [Segmentation quality control](#segmentation-quality-control), [Ground truth annotation](#ground-truth-annotation)

### Transcript-based segmentation

- **Input:** Transcript table, optionally with a prior nucleus or cell segmentation
- **Output:** Cell boundaries and the assignment of transcripts to cells
- **Related tasks:** [Cell segmentation](#cell-segmentation), [Transcript assignment](#transcript-assignment)

### Segmentation post-processing

- **Input:** Label image/mask
- **Output:** Refined label image/mask, e.g. expanded nuclei, matched nucleus and cell labels, small objects removed, labels merged across tile borders
- **Related tasks:** [Cell segmentation](#cell-segmentation)

### Transcript assignment

- **Input:** Transcript table and label image/mask or polygons
- **Output:** Count matrix (cells × genes)
- **Related tasks:** [Transcript-based segmentation](#transcript-based-segmentation), [Lateral spillover correction](#lateral-spillover-correction), [Cell-level quality control](#cell-level-quality-control)

### Segmentation quality control

- **Input:** Label image/mask with the image and, for transcriptomics, the transcript table; optionally ground truth annotations
- **Output:** Metrics such as cell size distribution, tissue coverage and fraction of transcripts inside cells; with ground truth, accuracy such as the F1 score at an IoU threshold
- **Related tasks:** [Cell segmentation](#cell-segmentation), [Transcript assignment](#transcript-assignment), [Ground truth annotation](#ground-truth-annotation)

### Ground truth annotation

- **Input:** Images
- **Output:** Manually annotated masks, points or cell labels to train or evaluate models
- **Related tasks:** [Model training and fine-tuning](#model-training-and-fine-tuning), [Segmentation quality control](#segmentation-quality-control)

### Model training and fine-tuning

- **Input:** Images with ground truth annotations, optionally a pretrained model
- **Output:** Trained model, e.g. for segmentation or classification
- **Related tasks:** [Ground truth annotation](#ground-truth-annotation), [Cell segmentation](#cell-segmentation), [Object classification](#object-classification)

## Quantification and features

### Marker intensity quantification

- **Input:** Multiplexed image and label image/mask
- **Output:** Feature matrix (cells × markers) of mean or total intensities
- **Related tasks:** [Lateral spillover correction](#lateral-spillover-correction), [Cell-level quality control](#cell-level-quality-control)

### Lateral spillover correction

- **Input:** Feature matrix or count matrix, with the label image/mask or polygons
- **Output:** Matrix with signal or transcripts from neighboring cells removed (e.g. REDSEA for protein)
- **Related tasks:** [Marker intensity quantification](#marker-intensity-quantification), [Transcript assignment](#transcript-assignment), [Transcript-based segmentation](#transcript-based-segmentation)

### Morphological feature extraction

- **Input:** Label image/mask or polygons
- **Output:** Shape features per cell, e.g. area, eccentricity, solidity
- **Related tasks:** [Marker intensity quantification](#marker-intensity-quantification), [Deep feature extraction](#deep-feature-extraction)

### Deep feature extraction

- **Input:** Image patches around each cell
- **Output:** Embedding per cell from a pretrained neural network applied to the image
- **Related tasks:** [Morphological feature extraction](#morphological-feature-extraction), [Clustering](#clustering), [Object classification](#object-classification)

### Pixel clustering

- **Input:** Multiplexed image, normalized per channel
- **Output:** Map of pixel clusters, each with a marker profile, e.g. from FlowSOM
- **Related tasks:** [Pixel classification](#pixel-classification), [Intensity normalization](#intensity-normalization), [Clustering](#clustering)

## Cell-level analysis

### Cell-level quality control

- **Input:** Count matrix or feature matrix with per-cell metrics
- **Output:** Table without low-quality cells, e.g. cells with few transcripts, extreme size or low signal, cells outside the tissue or in artifact regions, and cells with many negative-control counts
- **Related tasks:** [Transcript assignment](#transcript-assignment), [Transcript quality control](#transcript-quality-control), [Marker intensity quantification](#marker-intensity-quantification), [Artifact detection](#artifact-detection), [Segmentation quality control](#segmentation-quality-control), [Normalization and transformation](#normalization-and-transformation)

### Normalization and transformation

- **Input:** Count matrix or feature matrix
- **Output:** Normalized matrix, e.g. by cell size or total counts, with a log or arcsinh transform and scaling
- **Related tasks:** [Cell-level quality control](#cell-level-quality-control), [Batch correction](#batch-correction), [Clustering](#clustering)

### Batch correction

- **Input:** Normalized matrices from multiple samples or slides, or raw counts for models such as scVI
- **Output:** Matrix or embedding with technical differences between batches removed, e.g. with Harmony or scVI
- **Related tasks:** [Same-modality integration](#same-modality-integration), [Normalization and transformation](#normalization-and-transformation)

### Same-modality integration

- **Input:** Data from multiple samples of the same modality
- **Output:** Joint embedding of all samples, so cells can be clustered and typed together with shared labels
- **Related tasks:** [Batch correction](#batch-correction), [Clustering](#clustering)

### Dimensionality reduction

- **Input:** Normalized matrix, or raw counts for models such as scVI
- **Output:** Low-dimensional embedding, e.g. PCA or a learned embedding from a neural network such as scVI; UMAP for viewing
- **Related tasks:** [Clustering](#clustering), [Batch correction](#batch-correction)

### Clustering

- **Input:** Normalized matrix or embedding
- **Output:** Cluster label per cell
- **Related tasks:** [Cell typing](#cell-typing), [Dimensionality reduction](#dimensionality-reduction), [Pixel clustering](#pixel-clustering)

### Cell typing

- **Input:** Normalized matrix with clusters, marker lists or a reference dataset
- **Output:** Cell type label per cell
- **Related tasks:** [Clustering](#clustering), [Gating](#gating), [Label transfer](#label-transfer), [Object classification](#object-classification)

### Gating

- **Input:** Feature matrix (cells × markers)
- **Output:** Marker positivity and phenotype per cell, from thresholds on marker intensities, set by hand or with a Gaussian mixture model per marker
- **Related tasks:** [Cell typing](#cell-typing)

### Label transfer

- **Input:** Count matrix and an annotated reference dataset (e.g. single-cell RNA-seq)
- **Output:** Cell type label and confidence per cell
- **Related tasks:** [Cell typing](#cell-typing), [Multimodal integration](#multimodal-integration), [Gene imputation](#gene-imputation)

### Object classification

- **Input:** Per-cell features and a few manually labelled cells
- **Output:** Trained classifier and predicted class per cell
- **Related tasks:** [Cell typing](#cell-typing), [Ground truth annotation](#ground-truth-annotation), [Model training and fine-tuning](#model-training-and-fine-tuning)

## Cross-modality and 3D registration

### Cross-modality registration

- **Input:** A fixed and a moving image from different modalities (e.g. H&E and immunofluorescence, protein and RNA), of the same section (e.g. H&E after Xenium onto the DAPI image) or of adjacent sections, optionally with landmark pairs; transcripts or shapes can replace an image after rasterizing them, e.g. into a transcript density image
- **Output:** Transformation from the moving image's coordinate system (source) to the fixed image's (target), affine or non-rigid (e.g. a thin-plate spline), fitted on the landmark pairs or by an intensity-based method
- **Related tasks:** [Cycle registration](#cycle-registration), [Registration quality control](#registration-quality-control), [Applying a registration](#applying-a-registration), [Multimodal integration](#multimodal-integration), [3D reconstruction](#3d-reconstruction)

### Registration quality control

- **Input:** A registration, with the landmarks it was fitted on if any, and the fixed and moving images
- **Output:** Registration error in µm (residual and leave-one-out error on landmarks), a fold check of non-rigid transformations, landmark coverage of the tissue, and an overlay such as a checkerboard of both images
- **Related tasks:** [Cross-modality registration](#cross-modality-registration), [Cycle registration](#cycle-registration), [Applying a registration](#applying-a-registration)

### Applying a registration

- **Input:** A stored registration, and the images, masks, transcripts and shapes in the source coordinate system
- **Output:** The same data in the target coordinate system: as transformation metadata for an affine registration; for a non-rigid one, as warped copies of images and masks, and transcripts and shapes moved with the forward transformation
- **Related tasks:** [Cross-modality registration](#cross-modality-registration), [Registration quality control](#registration-quality-control), [Transcript assignment](#transcript-assignment)

### 3D reconstruction

- **Input:** Set of 2D section images/SpatialData objects
- **Output:** 3D volume or point cloud of the sections in one coordinate system
- **Related tasks:** [Cross-modality registration](#cross-modality-registration), [Z-projection and focus selection](#z-projection-and-focus-selection)

## Integration

### Multimodal integration

- **Input:** Data from different modalities (e.g. RNA and protein) on the same or adjacent sections, in a shared coordinate system
- **Output:** Joint representation per cell or region, e.g. a combined table or shared annotations
- **Related tasks:** [Cross-modality registration](#cross-modality-registration), [Label transfer](#label-transfer), [Gene imputation](#gene-imputation)

### Gene imputation

- **Input:** Count matrix and a single-cell reference dataset
- **Output:** Predicted expression of unmeasured genes per cell, with an estimate of uncertainty
- **Related tasks:** [Label transfer](#label-transfer), [Multimodal integration](#multimodal-integration)

## Spatial analysis

### Spatial graph construction

- **Input:** Cell centroids or polygons
- **Output:** Neighborhood graph, e.g. k-nearest neighbors, radius or Delaunay
- **Related tasks:** [Neighborhood enrichment analysis](#neighborhood-enrichment-analysis), [Niche identification](#niche-identification)

### Neighborhood enrichment analysis

- **Input:** Spatial graph and cell type labels
- **Output:** Enrichment or depletion score for each pair of cell types
- **Related tasks:** [Spatial graph construction](#spatial-graph-construction), [Co-localization analysis](#co-localization-analysis)

### Niche identification

- **Input:** Spatial graph and cell type labels
- **Output:** Niche or cellular neighborhood label per cell
- **Related tasks:** [Spatial graph construction](#spatial-graph-construction), [Spatial domain identification](#spatial-domain-identification)

### Spatial domain identification

- **Input:** Count matrix or feature matrix with spatial coordinates
- **Output:** Domain label per cell or bin, e.g. tissue layers or tumor and stroma
- **Related tasks:** [Niche identification](#niche-identification), [Segmentation-free analysis](#segmentation-free-analysis)

### Segmentation-free analysis

- **Input:** Transcript table
- **Output:** Cell-type or tissue-domain maps from local transcript neighborhoods, without cell boundaries
- **Related tasks:** [Binning](#binning), [Spatial domain identification](#spatial-domain-identification)

### Spatially variable gene detection

- **Input:** Count matrix with spatial coordinates
- **Output:** Genes or markers ranked by spatial pattern, e.g. by Moran's I
- **Related tasks:** [Spatial domain identification](#spatial-domain-identification)

### Co-localization analysis

- **Input:** Cell types or transcripts with spatial coordinates
- **Output:** Co-occurrence scores or cross-type K or L functions as a function of distance, computed from the coordinates rather than from the spatial graph
- **Related tasks:** [Neighborhood enrichment analysis](#neighborhood-enrichment-analysis), [Distance-based analysis](#distance-based-analysis)

### Distance-based analysis

- **Input:** Cell coordinates with cell types, and annotated regions (e.g. tumor border, vessels)
- **Output:** Distances of cells to regions or to other cell types, compared between groups
- **Related tasks:** [Region annotation](#region-annotation), [Co-localization analysis](#co-localization-analysis)

### Subcellular localization analysis

- **Input:** Transcript table and nucleus and cell masks
- **Output:** Localization patterns of genes within cells, e.g. nuclear, cytoplasmic or near the membrane
- **Related tasks:** [Transcript assignment](#transcript-assignment)

### Cell-cell communication analysis

- **Input:** Count matrix with cell types, spatial graph and a ligand-receptor database
- **Output:** Candidate ligand-receptor interactions between neighboring cell types
- **Related tasks:** [Neighborhood enrichment analysis](#neighborhood-enrichment-analysis)

### Differential analysis

- **Input:** Annotated tables from several samples per condition, with sample and condition metadata
- **Output:** Differences in cell type abundance, expression or spatial organization between conditions, tested with the sample as the unit (pseudobulk or mixed models) and corrected for multiple testing
- **Related tasks:** [Same-modality integration](#same-modality-integration), [Batch correction](#batch-correction), [Niche identification](#niche-identification)

## Visualization and annotation

These tasks are used at every stage: pyramid generation whenever a new image is written, and visualization and annotation to inspect the data and check results.

### Pyramid generation

- **Input:** Any full-resolution image, e.g. after import, stitching or preprocessing
- **Output:** Multiscale image (image pyramid) for fast viewing and tiled processing
- **Related tasks:** [Data import and format conversion](#data-import-and-format-conversion), [Interactive visualization](#interactive-visualization)

### Region annotation

- **Input:** Image, optionally with the cell table
- **Output:** Polygons for regions of interest, and labels for the cells inside them
- **Related tasks:** [Distance-based analysis](#distance-based-analysis), [Ground truth annotation](#ground-truth-annotation)

### Interactive visualization

- **Input:** Images, masks, transcripts and tables
- **Output:** Interactive view to explore data and check results
- **Related tasks:** [Pyramid generation](#pyramid-generation), [Region annotation](#region-annotation)
