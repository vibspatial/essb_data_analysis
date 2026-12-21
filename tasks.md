# Tasks

| Task name | Input | Output | Related tasks |
|---|---|---|---|
| Data import and format conversion | Raw instrument output: images, transcript tables, cell boundaries and metadata in vendor formats | Data in a standard format (e.g. SpatialData, OME-Zarr) with pixel size and coordinate systems | Pyramid generation |
| Pyramid generation | Full-resolution image | Multiscale image (image pyramid) for fast viewing and tiled processing | Data import and format conversion, Interactive visualization |
| Image stitching | Set of image tiles with information about their position | Stitched image from image tiles | Illumination correction, Image alignment/registration |
| Illumination correction | Image tiles or stitched image with uneven illumination (vignetting, visible tile borders) | Image with even illumination across tiles | Image stitching, Background and autofluorescence subtraction |
| Z-projection and focus selection | Z-stack of images | 2D image, e.g. a maximum intensity projection or the sharpest focal plane | Spot detection, Cell segmentation, 3D reconstruction |
| Image deconvolution | Raw image from the microscope, and the point spread function | Image with reduced blur and improved contrast | Spot detection, Z-projection and focus selection |
| Background and autofluorescence subtraction | Image with marker channels, optionally with background or blank imaging cycles | Image with background and autofluorescence signal removed | Illumination correction, Image denoising |
| Image denoising | Noisy image, e.g. IMC or MIBI images with hot pixels and shot noise | Denoised image | Background and autofluorescence subtraction, Spillover compensation |
| Spillover compensation | Mass cytometry image (IMC, MIBI) with signal spilling between mass channels, and a spillover matrix | Image with channel spillover removed | Image denoising |
| Contrast enhancement and intensity normalization | Image | Image with rescaled intensities, e.g. percentile clipping or CLAHE | Cell segmentation, Pixel clustering, Interactive visualization |
| Tissue detection | Whole-slide image | Tissue mask separating tissue from background | TMA dearraying, Artifact detection |
| TMA dearraying | Image of a tissue microarray | Position and identifier of each core, optionally one image per core | Tissue detection |
| Artifact detection | Image | Mask of tissue folds, tears, bubbles, debris and out-of-focus regions | Tissue detection, Image quality control |
| Image quality control | Images per channel and imaging cycle, with acquisition metadata | Report of signal-to-noise ratio, saturation, focus and staining quality per marker | Artifact detection, Background and autofluorescence subtraction |
| Image alignment/registration | Set of images | Stack of aligned images | Cross-modality registration, Image stitching, 3D reconstruction |
| Cross-modality registration | Images of the same or adjacent sections from different modalities (e.g. H&E and immunofluorescence, protein and RNA) | Transformation that maps one image onto the coordinate system of the other | Image alignment/registration, Multimodal integration, 3D reconstruction |
| Cell segmentation | Image with marker channel(s) for cell nuclei or cytoplasm | Outlines of segmented cells/nuclei in the form of label image/mask or polygons | Transcript-based segmentation, Segmentation post-processing, Segmentation quality control, Ground truth annotation |
| Transcript-based segmentation | Transcript table, optionally with a prior nucleus or cell segmentation | Cell boundaries and the assignment of transcripts to cells | Cell segmentation, Transcript assignment |
| Segmentation post-processing | Label image/mask | Refined label image/mask, e.g. expanded nuclei, matched nucleus and cell labels, small objects removed, labels merged across tile borders | Cell segmentation |
| Segmentation quality control | Label image/mask with the image and, for transcriptomics, the transcript table | Metrics such as cell size distribution, tissue coverage and fraction of transcripts inside cells | Cell segmentation, Transcript assignment |
| Ground truth annotation | Images | Manually annotated masks, points or cell labels to train or evaluate models | Model training and fine-tuning, Segmentation quality control |
| Model training and fine-tuning | Images with ground truth annotations, optionally a pretrained model | Trained model, e.g. for segmentation or classification | Ground truth annotation, Cell segmentation, Object classification |
| Spot detection | Images per imaging cycle and channel | Spot coordinates with intensities | Spot decoding, Image deconvolution |
| Spot decoding | Spot intensities across imaging cycles and channels, and a codebook | Transcript table with gene identity, coordinates and a quality score | Spot detection, Transcript filtering |
| Transcript filtering | Transcript table with quality scores, including negative control probes and blank codewords | Filtered transcript table and an estimate of the false discovery rate | Spot decoding, Transcript assignment |
| Transcript assignment | Transcript table and label image/mask or polygons | Count matrix (cells × genes) | Transcript-based segmentation, Cell-level quality control |
| Binning | Transcript table | Count matrix per spatial bin on a regular grid | Segmentation-free analysis |
| Segmentation-free analysis | Transcript table | Cell-type or tissue-domain maps from local transcript neighborhoods, without cell boundaries | Binning, Spatial domain identification |
| Subcellular localization analysis | Transcript table and nucleus and cell masks | Localization patterns of genes within cells, e.g. nuclear, cytoplasmic or near the membrane | Transcript assignment |
| Marker intensity quantification | Multiplexed image and label image/mask | Feature matrix (cells × markers) of mean or total intensities | Lateral spillover correction, Cell-level quality control |
| Lateral spillover correction | Feature matrix and label image/mask | Feature matrix with signal from neighboring cells removed | Marker intensity quantification |
| Morphological feature extraction | Label image/mask or polygons | Shape features per cell, e.g. area, eccentricity, solidity | Marker intensity quantification, Deep feature extraction |
| Deep feature extraction | Image patches around each cell | Embedding per cell from a pretrained neural network | Morphological feature extraction, Clustering, Object classification |
| Pixel classification | Image with a few manually labelled pixels | Class probability map per pixel, e.g. tissue, background or a structure of interest | Pixel clustering, Cell segmentation, Tissue detection |
| Pixel clustering | Multiplexed image, normalized per channel | Map of pixel clusters, each with a marker profile | Pixel classification, Clustering |
| Cell-level quality control | Count matrix or feature matrix with per-cell metrics | Table without low-quality cells, e.g. cells with few transcripts, extreme size or low signal | Transcript assignment, Marker intensity quantification, Normalization and transformation |
| Normalization and transformation | Count matrix or feature matrix | Normalized matrix, e.g. by cell size or total counts, with a log or arcsinh transform and scaling | Cell-level quality control, Batch correction, Clustering |
| Dimensionality reduction | Normalized matrix | Low-dimensional embedding, e.g. PCA or UMAP | Clustering, Batch correction |
| Clustering | Normalized matrix or embedding | Cluster label per cell | Cell typing, Dimensionality reduction, Pixel clustering |
| Cell typing | Normalized matrix with clusters, marker lists or a reference dataset | Cell type label per cell | Clustering, Gating, Label transfer, Object classification |
| Gating | Feature matrix (cells × markers) | Marker positivity and phenotype per cell, from thresholds on marker intensities | Cell typing |
| Label transfer | Count matrix and an annotated reference dataset (e.g. single-cell RNA-seq) | Cell type label and confidence per cell | Cell typing, Multimodal integration |
| Object classification | Per-cell features and a few manually labelled cells | Trained classifier and predicted class per cell | Cell typing, Ground truth annotation, Model training and fine-tuning |
| Batch correction | Normalized matrices from multiple samples or slides | Matrix or embedding with technical differences between batches removed | Same-modality integration, Normalization and transformation |
| Same-modality integration | Data from multiple samples of the same modality | Joint table and embedding with shared cluster or cell type labels | Batch correction |
| Multimodal integration | Data from different modalities (e.g. RNA and protein) on the same or adjacent sections, in a shared coordinate system | Joint representation per cell or region, e.g. a combined table or shared annotations | Cross-modality registration, Label transfer |
| 3D reconstruction | Set of 2D section images/SpatialData objects | 3D volume or point cloud of the sections in one coordinate system | Image alignment/registration, Cross-modality registration |
| Spatial graph construction | Cell centroids or polygons | Neighborhood graph, e.g. k-nearest neighbors, radius or Delaunay | Neighborhood enrichment analysis, Niche identification |
| Neighborhood enrichment analysis | Spatial graph and cell type labels | Enrichment or depletion score for each pair of cell types | Spatial graph construction, Co-localization analysis |
| Niche identification | Spatial graph and cell type labels | Niche or cellular neighborhood label per cell | Spatial graph construction, Spatial domain identification |
| Spatial domain identification | Count matrix or feature matrix with spatial coordinates | Domain label per cell or bin, e.g. tissue layers or tumor and stroma | Niche identification, Segmentation-free analysis |
| Spatially variable gene detection | Count matrix with spatial coordinates | Genes or markers ranked by spatial pattern, e.g. by Moran's I | Spatial domain identification |
| Co-localization analysis | Cell types or transcripts with spatial coordinates | Co-occurrence statistics as a function of distance, e.g. Ripley's K | Neighborhood enrichment analysis |
| Distance-based analysis | Cell coordinates with cell types, and annotated regions (e.g. tumor border, vessels) | Distances of cells to regions or to other cell types, compared between groups | Region annotation, Co-localization analysis |
| Cell-cell communication analysis | Count matrix with cell types, spatial graph and a ligand-receptor database | Candidate ligand-receptor interactions between neighboring cell types | Neighborhood enrichment analysis |
| Differential analysis | Annotated tables from samples in different conditions | Differences in cell type abundance, expression or spatial organization between conditions | Same-modality integration, Niche identification |
| Region annotation | Image, optionally with the cell table | Polygons for regions of interest, and labels for the cells inside them | Distance-based analysis, Ground truth annotation |
| Interactive visualization | Images, masks, transcripts and tables | Interactive view to explore data and check results | Pyramid generation, Region annotation |
