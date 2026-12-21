# Vocabulary

| Term | Category | Definition | Linked with |
|---|---|---|---|
| modality | Technology | The type of molecular or physical readout a technology measures, such as RNA, protein, metabolites or tissue morphology (e.g. H&E). |  |
| spatial transcriptomics | Technology | Technologies that measure gene expression (RNA) in tissue while keeping the position of each measurement, at the level of spots, cells or individual molecules. |  |
| imaging-based spatial transcriptomics | Technology | Spatial transcriptomics in which individual RNA molecules are detected in place by fluorescence microscopy over repeated cycles of hybridization or sequencing, usually for a targeted gene panel (e.g. Xenium, MERSCOPE, CosMx). |  |
| sequencing-based spatial transcriptomics | Technology | Spatial transcriptomics in which RNA, or probes bound to it, is captured on a surface carrying spatial barcodes and read out by next-generation sequencing, so each read can be mapped back to a spot or bin (e.g. Visium, Stereo-seq). |  |
| spatial proteomics | Technology | Technologies that measure proteins in tissue while keeping their position, most often by multiplexed imaging of antibody-labelled markers, and also by mass spectrometry. |  |
| spatial multi-omics | Technology | Measuring more than one modality (e.g. RNA and protein, or RNA and morphology) in the same tissue, on the same or on adjacent sections, and relating them in space. |  |
| same-section vs adjacent-section multi-omics | Technology | Whether different modalities are measured on the same tissue section, giving the same cells in each modality, or on neighboring sections, which needs registration and gives similar but not identical cells. |  |
| multiplexed imaging | Technology | Imaging many markers, often tens to more than a hundred, on the same tissue section, by cyclic staining, barcoded labels or mass spectrometry readout, beyond the few channels of a standard fluorescence microscope. |  |
| cyclic immunofluorescence | Technology | Multiplexed protein imaging by repeated cycles of staining with a few fluorescent antibodies, imaging, and removing or inactivating the signal before the next cycle (e.g. CyCIF, MACSima, COMET). |  |
| imaging mass cytometry (IMC) | Technology | Multiplexed protein imaging in which tissue stained with metal-tagged antibodies is ablated spot by spot with a laser and the metals are measured by mass cytometry, giving images of around 40 markers at about 1 µm resolution. |  |
| multiplexed ion beam imaging (MIBI) | Technology | Multiplexed protein imaging in which tissue stained with metal-tagged antibodies is scanned with an ion beam and the released metal ions are measured by time-of-flight mass spectrometry. |  |
| DNA-barcoded antibodies | Technology, Sample preparation | Antibodies conjugated to short DNA oligonucleotides, so each marker can be read out by hybridizing complementary fluorescent probes in cycles (e.g. PhenoCycler, formerly CODEX) or by sequencing. |  |
| metal-tagged antibodies | Technology, Sample preparation | Antibodies conjugated to isotopically pure metals, mostly lanthanides, that are read out by mass spectrometry in IMC and MIBI instead of by fluorescence. |  |
| fluorophore | Technology, Microscopy/Imaging | A fluorescent molecule that absorbs light at one wavelength and emits it at a longer one; used to label antibodies, probes or DNA so they can be detected by fluorescence microscopy. |  |
| signal removal (bleaching, elution) | Technology, Sample preparation | The step in cyclic imaging that removes or inactivates the signal of one cycle before the next, e.g. by photobleaching or chemically inactivating fluorophores, or by stripping (eluting) antibodies or probes. |  |
| mass spectrometry imaging | Technology | Imaging that records a mass spectrum at each position of a tissue section, giving maps of molecules such as metabolites, lipids or peptides, usually without labels (e.g. MALDI imaging). |  |
| targeted / untargeted | Technology | Targeted methods measure a predefined set of genes or proteins (a panel); untargeted methods aim to measure all molecules of a type, e.g. the whole transcriptome. |  |
| single-molecule FISH (smFISH) | Technology | Fluorescence in situ hybridization in which many fluorescent probes bind each RNA molecule, so every molecule appears as a diffraction-limited spot that can be counted. |  |
| in situ sequencing (ISS) | Technology | Imaging-based transcriptomics in which RNA (or cDNA) is targeted by probes, amplified in place, and its barcode is read out by cycles of sequencing chemistry under a microscope. |  |
| combinatorial barcoding | Technology | Encoding many genes with a limited number of colors and imaging rounds by giving each gene a unique combination of signals across rounds (its barcode), as in MERFISH and seqFISH. |  |
| probe | Technology | A short nucleic acid (oligonucleotide) designed to bind a specific RNA or DNA sequence, often carrying a fluorophore or a barcode for readout. |  |
| padlock probe | Technology | A linear probe whose two ends bind next to each other on the target, so they can be ligated into a circle that is then amplified by rolling circle amplification. |  |
| rolling circle amplification (RCA) | Technology | Copying a circular DNA template many times into one long DNA strand, which forms a bright, localized product that is easy to image. |  |
| signal amplification | Technology | Methods that increase the signal per target molecule, e.g. RCA, branched DNA or tyramide signal amplification, so single molecules or low-abundance proteins stand out from background. |  |
| barcode | Technology | A sequence, or pattern of signals, that uniquely identifies a gene, antibody or spatial position, so it can be decoded from the measured data. |  |
| codebook | Technology, Image analysis | The table that maps each barcode (codeword) to its gene, used to decode the signals measured across imaging rounds and channels. |  |
| error-correcting code | Technology, Image analysis | A barcode design in which valid codewords differ in several positions, so a single misread signal can be detected or corrected during decoding (e.g. in MERFISH). |  |
| negative control probe | Technology | A probe that targets a sequence absent from the sample, used to measure non-specific binding and false detections. |  |
| blank codeword | Technology, Image analysis | A valid codeword in the codebook that is not assigned to any gene; its detections estimate the rate of false decoding. |  |
| gene panel | Technology | The predefined set of genes measured in a targeted transcriptomics experiment, typically a few hundred to several thousand genes. |  |
| antibody panel | Technology | The set of antibodies, with their markers, clones, labels and cycle order, used in a multiplexed protein imaging experiment. |  |
| panel design | Technology | Choosing the genes or markers of a targeted panel so it answers the biological question, e.g. by covering the expected cell types and states, within technical limits such as optical crowding, signal strength and available channels. |  |
| specificity | Technology | The extent to which a measured signal comes only from the intended target, and not from off-target binding, cross-reactivity or background. |  |
| dynamic range | Technology, Microscopy/Imaging | The range between the weakest and the strongest signal that can be measured reliably, limited by noise and background at the low end and by saturation at the high end. |  |
| tissue section | Sample preparation | A thin slice of tissue, typically 4 to 10 µm thick, mounted on a slide for staining and imaging. |  |
| serial sections | Sample preparation | Consecutive sections cut from the same tissue block, used to measure different modalities on nearly identical tissue or to reconstruct 3D structure. |  |
| FFPE (formalin-fixed paraffin-embedded) | Sample preparation | Tissue fixed with formalin and embedded in paraffin wax, the standard for clinical archives; it preserves morphology well but fragments and cross-links RNA. |  |
| fresh frozen | Sample preparation | Tissue snap-frozen without fixation, often embedded in OCT, which preserves RNA better than FFPE but morphology less well, and must be stored at -80 °C. |  |
| tissue microarray (TMA) | Sample preparation | A block containing many small tissue cores from different samples or patients, so they can be sectioned, stained and imaged together on one slide. |  |
| staining | Sample preparation | Applying dyes, antibodies or probes to a tissue section to make specific structures or molecules visible. |  |
| antigen retrieval | Sample preparation | A pretreatment, usually with heat or enzymes, that reverses formalin cross-links in FFPE tissue so antibodies can reach their epitopes again. |  |
| antibody validation | Sample preparation | Testing that an antibody binds its intended target specifically and reproducibly in the tissue and protocol used, e.g. with positive and negative control tissue. |  |
| antibody titration | Sample preparation | Testing a range of antibody concentrations to find the one with the best signal-to-noise ratio. |  |
| RNA integrity | Sample preparation | How intact the RNA in a sample is, often measured as RIN or DV200; low integrity reduces detection efficiency in spatial transcriptomics. |  |
| tissue artifacts (folds, tears, bubbles, debris) | Sample preparation, Microscopy/Imaging | Damage or contamination from sample handling that causes false signal or missing tissue, and should be excluded from analysis. |  |
| field of view | Microscopy/Imaging | The area of the sample captured by the camera in one image; larger areas are imaged as several fields of view (tiles) and stitched together. |  |
| whole-slide image | Microscopy/Imaging | An image of an entire tissue section or slide, assembled from many tiles and often several gigapixels in size. |  |
| tile overlap | Microscopy/Imaging, Image analysis | The margin shared by neighboring tiles or fields of view, used to align them during stitching and to avoid cutting objects at tile borders in tiled processing. |  |
| region of interest | Microscopy/Imaging | A part of the sample selected for imaging or analysis, e.g. a tumor area or a tissue core. |  |
| imaging cycle / round | Microscopy/Imaging | One iteration of staining or hybridization, imaging and signal removal in a cyclic imaging experiment; each cycle adds a set of markers or barcode bits. |  |
| optical channel | Microscopy/Imaging | One combination of excitation and emission filters (one color) in which an image is acquired; each channel normally records one fluorophore. |  |
| reference channel | Microscopy/Imaging, Image analysis | A channel imaged in every cycle, usually the nuclear stain, used to register the images of different cycles to each other. |  |
| nuclear stain (e.g. DAPI) | Microscopy/Imaging | A dye that binds DNA and marks cell nuclei; used for nucleus segmentation and as the reference channel for registration. |  |
| membrane / cell boundary stain | Microscopy/Imaging | A stain for cell membranes or cytoplasm, e.g. antibodies against membrane proteins, that marks cell outlines and helps segment whole cells and not only nuclei. |  |
| marker | Microscopy/Imaging | A gene or protein whose level identifies a cell type, cell state or structure; in multiplexed imaging, also the target of one antibody or probe channel. |  |
| spatial resolution | Microscopy/Imaging | The smallest distance between two points that can still be told apart in the data, set by the optics, the pixel size or the spot or bin size of the technology. |  |
| pixel size | Microscopy/Imaging, Data types | The physical distance in the sample that one image pixel represents (e.g. 0.2 µm per pixel); needed to convert pixel coordinates to physical units. |  |
| z-stack | Microscopy/Imaging | A series of images of the same field of view taken at different focal depths, capturing the sample in 3D. |  |
| point spread function (PSF) | Microscopy/Imaging | The image a microscope produces of a single point of light; it describes the blur introduced by the optics and is used in deconvolution. |  |
| diffraction limit | Microscopy/Imaging | The smallest distance, roughly 200 to 300 nm laterally for visible light, at which a conventional light microscope can separate two point sources. |  |
| optical crowding | Technology, Microscopy/Imaging | Target molecules so dense that their spots overlap in the image and cannot be detected or decoded separately; it limits panel size and the detection of highly expressed genes in imaging-based transcriptomics. |  |
| single-cell resolution, subcellular resolution, ... | Technology, Microscopy/Imaging | Whether a technology resolves individual cells (single-cell), structures within cells down to single molecules (subcellular), or only groups of cells in spots or bins (multicellular). |  |
| detection efficiency, sensitivity | Technology, Microscopy/Imaging | The fraction of target molecules present in the sample that a technology detects; higher sensitivity gives more counts per cell and better detection of lowly expressed genes. |  |
| signal-to-noise ratio (SNR) | Microscopy/Imaging, Image analysis | The strength of the true signal relative to background and noise; with a low SNR, markers or spots are hard to separate from background. |  |
| background | Microscopy/Imaging | Signal that does not come from the target, e.g. from autofluorescence, non-specific binding or the camera offset. |  |
| autofluorescence | Microscopy/Imaging | Fluorescence emitted by the tissue itself, e.g. by collagen, elastin, red blood cells or lipofuscin, independent of the stains; it adds background to fluorescence images. |  |
| photobleaching | Microscopy/Imaging | Permanent loss of fluorescence of a fluorophore after exposure to light; unwanted during imaging, but used on purpose to remove signal between cycles. |  |
| spectral overlap / bleed-through | Microscopy/Imaging | Signal of one fluorophore that is also recorded in the channel of another, because their emission spectra overlap. |  |
| channel spillover (IMC, MIBI) | Microscopy/Imaging | Signal of one metal isotope that appears in the channel of another mass, due to isotopic impurities, oxidation or neighboring masses. |  |
| hot pixels | Microscopy/Imaging | Single pixels with abnormally high values caused by detector defects or noise, common in IMC and MIBI images. |  |
| chromatic aberration | Microscopy/Imaging | A shift or blur between channels because the optics focus different wavelengths slightly differently, which misaligns signals across colors. |  |
| uneven illumination (vignetting, shading) | Microscopy/Imaging | Intensity that varies systematically across a field of view, usually darker at the edges, which leaves visible tile borders after stitching. |  |
| saturation | Microscopy/Imaging | Signal above the maximum value the detector or image format can store, so bright regions are clipped and true intensity differences are lost. |  |
| bit depth | Microscopy/Imaging, Data types | The number of bits used to store each pixel value (e.g. 8, 12 or 16), which sets how many intensity levels an image can hold. |  |
| out-of-focus blur | Microscopy/Imaging | Blur in regions that were not in the focal plane during imaging, which lowers resolution and can hide spots or cell borders. |  |
| count matrix | Image analysis | A table with one row per cell, spot or bin and one column per gene, holding the number of transcripts detected; the main input for downstream analysis of transcriptomics data. |  |
| feature matrix | Image analysis, Downstream analysis | A table with one row per cell or other object and one column per feature, e.g. mean marker intensities, shape measures or embeddings. |  |
| spatial coordinates | Image analysis | The position of a cell, transcript or other object in the sample, in pixels or physical units within a coordinate system. |  |
| centroid | Image analysis | The center point of a segmented object, often used as the position of a cell in spatial analysis. |  |
| label image/mask | Image analysis | An image in which each pixel holds an integer identifying the object it belongs to (0 for background), used to store segmentation results; a binary mask only separates foreground from background. |  |
| polygons | Image analysis | Vector outlines of objects such as cells or regions, stored as lists of vertex coordinates instead of pixels. |  |
| bounding box | Image analysis | The smallest rectangle, or box in 3D, that contains an object or region, used for cropping and spatial queries. |  |
| metadata | Image analysis | Information that describes the data, such as pixel size, channel names, acquisition settings, sample information and processing steps. |  |
| annotations | Image analysis | Labels added to the data by people or algorithms, such as cell types, regions or quality flags. |  |
| pyramidization | Image analysis, Data types | Building a multiscale image (image pyramid) by repeatedly downsampling the full-resolution image, so it can be viewed and processed quickly at any zoom level. |  |
| image preprocessing | Image analysis | Steps that correct and prepare raw images before analysis, such as illumination correction, background subtraction, denoising, registration and stitching. |  |
| illumination correction (flat-field correction) | Image analysis | Correcting uneven illumination across fields of view by dividing by an estimated flat-field profile and subtracting a dark-field profile, e.g. with BaSiC. |  |
| background subtraction | Image analysis | Removing background signal from images, e.g. by subtracting a blank cycle, a smoothed estimate of the background or a constant offset. |  |
| denoising | Image analysis | Reducing random noise in images while keeping the true signal, with filters or trained models. |  |
| spillover compensation | Image analysis | Correcting mass cytometry images for channel spillover with a spillover matrix, usually measured on single-stained controls. |  |
| contrast enhancement | Image analysis | Adjusting the intensity range of an image, e.g. by percentile clipping or adaptive histogram equalization (CLAHE), so structures are easier to see or segment. |  |
| intensity normalization | Image analysis | Rescaling image intensities to a common range or distribution so they can be compared across channels, cycles, tiles or samples. |  |
| image filtering | Image analysis | Computing each pixel from its neighborhood, e.g. Gaussian, median or min-max filtering, to reduce noise or remove background. |  |
| maximum intensity projection | Image analysis | Combining a z-stack into one 2D image by keeping, for each pixel, the highest value across all focal planes. |  |
| tissue detection | Image analysis | Finding the part of an image that contains tissue, as opposed to empty slide, to restrict processing and analysis to it. |  |
| artifact detection | Image analysis | Finding regions with tissue artifacts, staining problems or imaging defects, such as folds, debris or out-of-focus areas, so they can be excluded from analysis. |  |
| TMA dearraying | Image analysis | Locating each core in an image of a tissue microarray and linking it to its sample, often cropping each core into its own image. |  |
| deconvolution | Image analysis | In imaging, computationally reversing the blur of the point spread function to sharpen an image. In sequencing-based spatial transcriptomics, the term also means estimating the mix of cell types in each spot. |  |
| stitching | Image analysis | Combining overlapping tiles or fields of view into one large image, using their stage positions and the image content in the overlaps. |  |
| tiling | Image analysis | Splitting a large image into smaller tiles or chunks so it can be processed piece by piece, in parallel or with limited memory. |  |
| segmentation | Image analysis | Dividing an image into meaningful regions, most often finding the pixels that belong to each nucleus or cell. |  |
| nucleus segmentation | Image analysis | Segmentation of cell nuclei, usually from a nuclear stain such as DAPI; easier and more reliable than whole-cell segmentation. |  |
| cell segmentation | Image analysis | Segmentation of whole cells, including the cytoplasm, usually from a nuclear stain combined with membrane or cytoplasm markers, or by expanding nuclei. |  |
| instance segmentation | Image analysis | Segmentation that separates individual objects, e.g. each cell, and gives each its own label. |  |
| semantic segmentation | Image analysis | Segmentation that assigns a class to each pixel, e.g. tissue, tumor or background, without separating individual objects. |  |
| transcript-based segmentation | Image analysis | Defining cell boundaries from the positions and gene identities of detected transcripts, optionally combined with a nucleus segmentation (e.g. Baysor, Proseg). |  |
| segmentation-free analysis | Image analysis, Downstream analysis | Analysis of transcript or pixel data without cell boundaries, e.g. based on the gene expression in the neighborhood of each transcript or pixel. |  |
| label expansion | Image analysis | Growing each segmented nucleus outward by a fixed distance, without overlapping its neighbors, to approximate the whole cell. |  |
| segmentation post-processing | Image analysis | Cleaning up a segmentation, e.g. removing objects that are too small or too large, matching nucleus and cell labels, expanding labels, and merging labels split across tile borders. |  |
| tiled segmentation | Image analysis | Segmenting a large image tile by tile, with overlap between tiles, and merging the results so that objects on tile borders are segmented once and consistently. |  |
| segmentation quality control | Image analysis | Checking a segmentation for errors such as over- and under-segmentation, with metrics such as cell size, tissue coverage or the fraction of transcripts inside cells, and by visual inspection. |  |
| Voronoi tessellation | Image analysis | Dividing an image into regions so that each pixel belongs to its nearest seed point, e.g. the nearest nucleus; a simple way to approximate cell boundaries. |  |
| rasterization / vectorization | Image analysis, Data types | Converting between vector geometries (points, polygons) and raster images (pixels, label images): rasterization draws geometries onto a pixel grid, vectorization traces pixel regions into polygons. |  |
| alignment/registration | Image analysis | Finding the transformation that maps one image or dataset onto another so the same structures overlap, e.g. across imaging cycles, sections or modalities. |  |
| rigid / affine / non-rigid transformation | Image analysis | Classes of transformations used in registration: rigid allows rotation and translation, affine also allows scaling and shearing, and non-rigid allows local deformations. |  |
| landmark-based registration | Image analysis | Registration that computes the transformation from matching points (landmarks) identified in both images, by hand or automatically. |  |
| cross-modality registration | Image analysis | Registration of images from different modalities, e.g. H&E with immunofluorescence or protein with RNA images, in which the same structures look different. |  |
| 3D reconstruction | Image analysis | Building a 3D representation of a tissue from serial 2D sections or z-stacks by registering them and stacking them in one coordinate system. |  |
| object detection | Image analysis | Locating objects in an image, usually with a bounding box or center point, without necessarily outlining their exact shape. |  |
| tracking | Image analysis | Following the same objects, e.g. cells, over time in time-lapse images. |  |
| feature extraction | Image analysis | Computing numeric descriptors per object or region, e.g. marker intensities, shape measures or learned embeddings, for downstream analysis. |  |
| marker intensity quantification | Image analysis | Computing the level of each marker per cell, such as the mean or total intensity of each channel within each segmented cell, from a multiplexed image and a segmentation. |  |
| lateral spillover | Image analysis | Signal from one cell that is attributed to its neighbor because the cells touch, the segmentation is imperfect or the signal is blurred; it creates false marker co-expression. |  |
| morphological features | Image analysis | Shape and size measures of segmented objects, such as area, perimeter, eccentricity and solidity. |  |
| deep features / embeddings | Image analysis, Downstream analysis | Numeric vectors that a neural network computes from an image patch or cell, capturing visual patterns that can be used for clustering or classification. |  |
| pixel classification | Image analysis | Assigning each pixel a class, e.g. tissue, background or a structure, with a classifier trained on a few pixels labelled by the user, as in ilastik. |  |
| pixel clustering | Image analysis | Grouping pixels by their marker profiles without labels, to find recurring signal patterns in multiplexed images (e.g. Pixie). |  |
| object classification | Image analysis, Downstream analysis | Assigning each segmented object a class with a classifier trained on the features of a few objects labelled by hand. |  |
| ground truth | Image analysis | Reference data taken to be correct, usually manual annotations, used to train models and to evaluate results. |  |
| pretrained model | Image analysis, Downstream analysis | A model already trained on large datasets that can be used directly or fine-tuned, e.g. a generalist cell segmentation model. |  |
| fine-tuning | Image analysis, Downstream analysis | Training a pretrained model further on a small set of annotated data from one's own images, to improve its results on them. |  |
| foundation model | Image analysis, Downstream analysis | A large model trained on very broad data, often without labels, whose representations can be adapted to many tasks (e.g. pathology or single-cell foundation models). |  |
| H&E image | Microscopy/Imaging | A brightfield image of tissue stained with hematoxylin, which colors nuclei blue-purple, and eosin, which colors cytoplasm and extracellular matrix pink; the standard stain in histopathology. |  |
| immunofluorescence image | Microscopy/Imaging | A fluorescence image of tissue stained with antibodies carrying fluorophores, directly or through secondary antibodies, showing where specific proteins are. |  |
| spot detection | Image analysis | Finding the positions of small, bright, diffraction-limited spots in an image, such as single RNA molecules or amplification products. |  |
| spot decoding | Image analysis | Determining which gene each detected spot belongs to, by matching its signals across rounds and channels to the codebook. |  |
| transcript | Image analysis, Data types | In imaging-based transcriptomics, one detected RNA molecule, with its gene identity, its position and often a quality score. |  |
| quality score | Image analysis | A value per transcript that expresses how confident its decoding is (e.g. a Phred-scaled QV), used to filter out unreliable detections. |  |
| false discovery rate | Image analysis, Downstream analysis | The expected fraction of false detections among the reported ones, e.g. estimated from blank codewords or negative control probes. |  |
| transcript assignment | Image analysis | Linking each detected transcript to the cell it lies in, or to none, using a segmentation, to build a count matrix. |  |
| transcript density | Image analysis | The number of transcripts per unit area or per cell, used to judge data quality and crowding and to find tissue regions. |  |
| binning | Image analysis, Downstream analysis | Aggregating transcripts or spots on a regular grid of square bins, giving a count matrix per bin instead of per cell. |  |
| cell typing | Image analysis | Assigning a cell type to each cell based on its measured gene or protein profile. |  |
| cell phenotyping | Image analysis, Downstream analysis | Assigning cell types or cell states to cells from their marker profiles; the term commonly used for cell typing in spatial proteomics. |  |
| marker gene | Downstream analysis | A gene whose expression is characteristic of a cell type or state, used to identify it. |  |
| gating | Image analysis, Downstream analysis | Classifying cells by setting thresholds on one or two markers at a time, as in flow cytometry, to call them positive or negative and define phenotypes. |  |
| marker positivity | Image analysis, Downstream analysis | Whether a cell counts as positive for a marker, i.e. above a threshold that separates true expression from background. |  |
| label transfer | Downstream analysis | Assigning labels, e.g. cell types, to spatial data by mapping them from an annotated reference dataset such as a single-cell RNA-seq atlas. |  |
| reference dataset | Downstream analysis | An annotated dataset, often single-cell RNA-seq, used to interpret or label new data. |  |
| clustering | Image analysis, Downstream analysis | Grouping cells, pixels or spots with similar profiles without predefined labels, e.g. with Leiden, k-means or FlowSOM. |  |
| quality control | Image analysis, Downstream analysis | Checking the data at each step (images, segmentation, transcripts, cells) and removing or flagging low-quality parts before analysis. |  |
| normalization | Downstream analysis | Adjusting measured values so they can be compared between cells and samples, e.g. correcting for cell size, total counts or staining intensity. |  |
| arcsinh transformation | Downstream analysis | A transformation, usually with a cofactor, that compresses high intensities and is close to linear near zero; standard for cytometry and multiplexed protein intensities. |  |
| log transformation | Downstream analysis | Taking the logarithm of values, usually log(1 + x) for counts, to reduce the skew of count or intensity distributions. |  |
| dimensionality reduction | Downstream analysis | Representing high-dimensional profiles with fewer dimensions that keep the main structure, e.g. PCA for analysis or UMAP for visualization. |  |
| spatial domain | Image analysis, Downstream analysis | A tissue region with a consistent cell composition or expression profile, e.g. a cortical layer or a tumor area, identified from the data. |  |
| niche | Image analysis, Downstream analysis | The local environment of a cell, i.e. the cells and signals around it; also a recurring local composition of cell types found across the tissue. |  |
| cellular neighborhood | Image analysis, Downstream analysis | A group of cells whose surroundings have a similar cell type composition, found by clustering the neighborhood composition of each cell. |  |
| spatial graph | Downstream analysis | A graph that connects each cell to its spatial neighbors, e.g. its k nearest neighbors, all cells within a radius, or its neighbors in a Delaunay triangulation. |  |
| neighborhood enrichment | Downstream analysis | Testing whether cells of two types are neighbors more or less often than expected by chance, by comparison with random permutations of the cell labels. |  |
| co-occurrence | Downstream analysis | How often two cell types or genes are found together within a given distance, often reported as a function of distance. |  |
| Ripley's K / L function | Downstream analysis | Statistics that compare the number of points within a distance r of each point with the number expected under complete spatial randomness, to detect clustering or dispersion at different scales; L is a variance-stabilized form of K. |  |
| spatial autocorrelation | Downstream analysis | The degree to which values at nearby locations are more similar, or more different, than expected by chance, measured e.g. with Moran's I or Geary's C. |  |
| spatially variable genes | Downstream analysis | Genes whose expression shows a non-random spatial pattern across the tissue. |  |
| cell-cell communication | Downstream analysis | Signaling between cells, e.g. through ligands and receptors, inferred in spatial data from the expression of interacting genes in neighboring cells. |  |
| ligand-receptor analysis | Downstream analysis | Inferring possible cell-cell communication by testing whether a ligand and its receptor are expressed in neighboring or co-localized cell types, using a database of known pairs. |  |
| distance-based analysis | Downstream analysis | Analysis of distances between cells or to structures, e.g. how far immune cells are from the tumor border or from blood vessels. |  |
| co-localization | Image analysis | Whether two signals, molecules or cell types occur at the same place more often than expected by chance; at pixel level, also the overlap of two markers. |  |
| subcellular localization | Image analysis | Where in the cell a molecule is found, e.g. in the nucleus, in the cytoplasm or near the membrane. |  |
| integration | Downstream analysis | Combining datasets from different samples, batches or modalities into a common representation for joint analysis. |  |
| batch effect | Downstream analysis | Technical differences between groups of samples processed at different times, on different slides or in different runs, which can hide or mimic biological differences. |  |
| batch correction | Downstream analysis | Removing batch effects from data while keeping biological variation, e.g. with Harmony or scVI. |  |
| multimodal integration | Downstream analysis | Combining data from different modalities, e.g. RNA, protein and morphology, measured on the same or adjacent sections, into one joint analysis. |  |
| differential expression | Downstream analysis | Testing which genes or proteins differ in level between groups of cells, such as cell types, regions or conditions. |  |
| differential abundance | Downstream analysis | Testing whether the proportion of a cell type or cell state differs between conditions or regions. |  |
| multi-sample analysis | Downstream analysis | Analysis across several samples, e.g. patients or conditions, that accounts for variation between samples, as opposed to analyzing a single section. |  |
| deep learning | Image analysis, Downstream analysis | Machine learning with neural networks of many layers, which learn features directly from data such as images; used e.g. for segmentation, classification and denoising. |  |
| neural network | Image analysis, Downstream analysis | A model built from layers of connected units with learned weights, which maps inputs such as images to outputs such as masks or classes. |  |
| benchmarking | Image analysis, Downstream analysis | Systematically comparing methods or technologies on the same data with agreed metrics, to find out which works best for a task. |  |
| reproducibility | Image analysis, Downstream analysis | Whether the same results are obtained when an analysis is repeated, either on the same data with the same code or on new data with the same protocol. |  |
| biological replicate vs technical replicate | Image analysis, Downstream analysis | Biological replicates are independent samples, e.g. different animals or patients, and capture biological variation; technical replicates are repeated measurements of the same sample and capture technical variation. |  |
| interactive visualization | Image analysis, Downstream analysis | Exploring images, segmentations, transcripts and tables in a viewer that supports zooming, panning and selection, e.g. napari or Vitessce. |  |
| AnnData | Data types | A Python data structure for annotated matrices: a cells × features matrix with tables annotating the cells and the features; the standard table format of the scverse ecosystem, saved as h5ad or Zarr. |  |
| AnnData components (X, obs, var, obsm, layers, uns) | Data types | The parts of an AnnData object: X holds the main matrix, obs and var annotate cells and features, obsm holds per-cell arrays such as coordinates or embeddings, layers holds alternative matrices, and uns holds unstructured metadata. |  |
| SpatialData | Data types | A Python framework and Zarr-based file format from scverse that stores the images, labels, points, shapes and tables of a spatial omics dataset together, with their coordinate systems. |  |
| SpatialData elements (images, labels, points, shapes, tables) | Data types | The building blocks of a SpatialData object: images (raster images), labels (segmentation masks), points (e.g. transcripts), shapes (polygons and circles) and tables (AnnData annotating the other elements). |  |
| coordinate system | Data types | A named reference frame, with axes and units, in which elements are placed so that the images, masks and points of a sample can be overlaid. |  |
| coordinate transformation | Data types, Image analysis | A mapping between coordinate systems, e.g. a scaling, translation, rotation or affine transformation, that places an element in a coordinate system. |  |
| region key / instance key | Data types | The columns of a SpatialData table that link each row to an element, e.g. a labels layer (region key), and to an object in it, e.g. a cell label (instance key). |  |
| multiscale image (image pyramid) | Data types | An image stored at several resolutions, from full resolution down to small overviews, so viewers and algorithms read only the level they need. |  |
| transcript table | Data types | A table with one row per detected transcript, holding at least its coordinates and gene, often with a quality score, z-plane and cell assignment. |  |
| OME-TIFF | Data types | A TIFF-based image format with OME-XML metadata such as pixel size and channel names, widely used for microscopy images, including multiscale whole-slide images. |  |
| OME-NGFF | Data types | The Next-Generation File Format specification of the Open Microscopy Environment for large, multiscale bioimaging data in chunked, cloud-friendly storage, implemented with Zarr. |  |
| OME-Zarr | Data types | Image data stored in Zarr following the OME-NGFF specification; the format of images and labels in SpatialData. |  |
| h5ad | Data types | The HDF5-based file format for AnnData objects. |  |
| Zarr | Data types | A format for chunked, compressed N-dimensional arrays stored as many small files or objects, which allows parallel and partial reading and writing, also from cloud storage. |  |
| chunk | Data types | A block of a large array that is stored and processed as one unit, so data larger than memory can be read and computed piece by piece. |  |
| Parquet | Data types | A column-oriented file format for tables that is efficient for large tables such as transcript tables; used for points in SpatialData. |  |
| GeoJSON | Data types | A JSON-based text format for geometries such as points and polygons with their properties, used e.g. to exchange annotations with QuPath. |  |
| GeoDataFrame | Data types | A table from GeoPandas in which one column holds geometries such as points or polygons; used for shapes in SpatialData. |  |
| Dask | Data types | A Python library for parallel and out-of-core computing that splits arrays and tables into chunks and processes them lazily. |  |
| Xarray | Data types | A Python library for labelled N-dimensional arrays with named dimensions and coordinates; SpatialData uses it for images and labels. |  |
| vendor file formats (e.g. MCD, QPTIFF, CZI) | Data types | Proprietary or instrument-specific formats in which platforms write their raw data, which usually need conversion to open formats before analysis. |  |
| pipeline | Image analysis, Downstream analysis | A fixed sequence of processing steps that turns raw data into results, usually automated and run end to end. |  |
| workflow | Downstream analysis, Image analysis | The ordered steps of an analysis, possibly including manual and interactive steps; automated workflows are often run with a workflow manager such as Snakemake or Nextflow. |  |
| container | Downstream analysis, Image analysis | A packaged software environment, e.g. a Docker or Apptainer image, that contains an application and all its dependencies, so it runs the same on any machine. |  |
| lazy loading | Data types, Image analysis | Reading data from disk only when it is needed, instead of loading everything into memory at once. |  |
| out-of-core processing | Data types, Image analysis | Processing data larger than memory by reading and computing it in chunks from disk. |  |
