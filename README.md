# Awesome AI for Science

Open AI models for biology, chemistry and the physical sciences: what each one does, what its licence allows, and where you can run it without a GPU.

This is the public catalogue behind [Corollary](https://corollary-labs.com/?utm_source=github&utm_medium=awesome-list), an AI research agent for scientific discovery, as a list you can read, search and fork. It is rebuilt from the catalogue every week, so it does not drift.

**420** models (218 run online) · **51** bioinformatics programs · **118** databases (108 queried live) · **143** nf-core pipelines · **257** datasets · updated 2026-12-14

## How to read it

- Every name links to a page that explains the model: how it works, what it is good and bad at, how to cite it, and its licence.
- The models in the tables below **run online**: press Run on the page, call the [API](https://corollary-labs.com/developers), or ask the [research agent](https://corollary-labs.com/agent) and it runs them for you. No GPU, nothing to install.
- **Commercial use** is our reading of the licence: ✅ permitted, ⚠️ check the licence (custom terms, or code and weights licensed differently), 🚫 non-commercial only. It is a reading aid, not legal advice.

## Contents

**Models that run online, by task**

- [Protein structure prediction](#protein-structure-prediction)
- [Protein design](#protein-design)
- [Protein language models](#protein-language-models)
- [Molecular docking and binding affinity](#molecular-docking-and-binding-affinity)
- [Antibody design and analysis](#antibody-design-and-analysis)
- [DNA and genomics models](#dna-and-genomics-models)
- [Single-cell foundation models](#single-cell-foundation-models)
- [Chemistry and ADMET prediction](#chemistry-and-admet-prediction)
- [Molecular simulation and materials](#molecular-simulation-and-materials)
- [Pathology and medical imaging](#pathology-and-medical-imaging)
- [Biomedical language models](#biomedical-language-models)
- [Weather, climate and Earth observation](#weather-climate-and-earth-observation)
- [Genome assembly and quality](#genome-assembly-and-quality)
- [Phage and virus genomics](#phage-and-virus-genomics)
- [CRISPR analysis](#crispr-analysis)
- [Sequence search, alignment and phylogenetics](#sequence-search-alignment-and-phylogenetics)
- [Sequencing read analysis](#sequencing-read-analysis)

**The full lists**

- [All 420 models, A–Z](models.md), including the ones listed for reference
- [Which models allow commercial use?](commercial-use.md)
- [51 bioinformatics programs](programs.md)
- [118 scientific databases](databases.md)
- [143 nf-core pipelines](pipelines.md)
- [257 datasets](datasets.md)
- [The same thing as data](#as-data): CSV and JSON

## Models that run online, by task

### Protein structure prediction

14 run online; 11 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**AlphaFold DB Lookup**](https://corollary-labs.com/models/alphafold-db) | DeepMind / EMBL-EBI | Retrieve pre-computed AlphaFold protein structures and confidence scores across 247 million UniProt entries. | CC BY 4.0 | ✅ Permitted |
| [**ESMFold**](https://corollary-labs.com/models/esmfold2) | Meta AI (FAIR) | Predicts all-atom 3D protein structures directly from single amino acid sequences without alignments in seconds. | MIT | ✅ Permitted |
| [**PDB Structure Fetch**](https://corollary-labs.com/models/pdb-fetch) | RCSB Protein Data Bank | Retrieves experimentally determined protein coordinates and metadata for any PDB entry. | CC0 | ✅ Permitted |
| [**Boltz-2**](https://corollary-labs.com/models/boltz-2) | MIT × Recursion | Predicts 3D complex structures and binding affinities for protein-ligand pairs in a single forward pass. | MIT | ✅ Permitted |
| [**Chai-1**](https://corollary-labs.com/models/chai-1) | Chai Discovery | Predicts 3D structures of multimodal biochemical complexes, including proteins, nucleic acids, and small molecules. | Chai Discovery Community License | ⚠️ Check the licence |
| [**ESMFold2**](https://corollary-labs.com/models/biohub-esmfold2) | biohub | Predicts all-atom 3D structures for proteins, nucleic acids, and ligands from sequence or sequence alignments. | See model card | ⚠️ Check the licence |
| [**ESMFold2-Experimental**](https://corollary-labs.com/models/biohub-esmfold2-experimental) | biohub | Predicts all-atom protein structures and confidence metrics from sequences for experimental evaluation. | See model card | ⚠️ Check the licence |
| [**ESMFold2-Experimental-Fast**](https://corollary-labs.com/models/biohub-esmfold2-experimental-fast) | biohub | A fast, experimental protein structure prediction model generating all-atom coordinates from amino acid sequences. | See model card | ⚠️ Check the licence |
| [**ESMFold2-Fast**](https://corollary-labs.com/models/biohub-esmfold2-fast) | biohub | Predicts all-atom 3D protein structures rapidly from single amino acid sequences for high-throughput screening. | See model card | ⚠️ Check the licence |
| [**ESMFold2.1**](https://corollary-labs.com/models/esmfold2-1) | Biohub | Fold a protein from its sequence, with confidence scores retrained to stop overrating disordered regions. | MIT | ✅ Permitted |
| [**ESMFold2.1-Fast**](https://corollary-labs.com/models/esmfold2-1-fast) | Biohub | The speed-tuned, single-sequence ESMFold2.1: fold a protein from its sequence, with the retrained confidence scores. | MIT | ✅ Permitted |
| [**ImmuneBuilder**](https://corollary-labs.com/models/immunebuilder) | Oxford Protein Informatics Group | Fast structure prediction for antibodies, nanobodies, and T-cell receptors across full repertoires. | BSD-3-Clause | ✅ Permitted |
| [**La-Ribo**](https://corollary-labs.com/models/la-ribo) | GENTEL Lab, Shanghai Jiao Tong University | Generates de novo RNA sequences and heavy-atom 3D structures jointly from a specified sequence length. | MIT | ✅ Permitted |
| [**OpenDDE (v1)**](https://corollary-labs.com/models/opendde) | Aureka | An all-atom biomolecular foundation model using co-folding for structure prediction and drug discovery. | Apache-2.0 (v1 weights and code) | ✅ Permitted |

[Compare all 25 and how to choose between them →](https://corollary-labs.com/run/protein-structure-prediction)

### Protein design

7 run online; 5 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**ProGen2**](https://corollary-labs.com/models/progen2) | Salesforce Research | Generates protein and antibody sequences conditionally using autoregressive language modelling. | BSD-3-Clause | ✅ Permitted |
| [**ProteinMPNN**](https://corollary-labs.com/models/proteinmpnn) | Baker Lab | Generates amino acid sequences predicted to fold into specified target protein backbone structures. | MIT | ✅ Permitted |
| [**RFDiffusion**](https://corollary-labs.com/models/rfdiffusion) | Baker Lab / Institute for Protein Design | Generates de novo protein backbones and targeted binders using SE(3) denoising diffusion. | Non-commercial (BSD-derived) | 🚫 Non-commercial only |
| [**AntiFold**](https://corollary-labs.com/models/antifold) | Hummer et al., DTU | An antibody inverse folding model that designs CDR sequences tailored to antibody backbone frameworks. | BSD-3-Clause | ✅ Permitted |
| [**ESM-IF1**](https://corollary-labs.com/models/esm-if1) | Meta FAIR | Generates protein sequences for specified backbone structures using ESM2 language model representations. | MIT | ✅ Permitted |
| [**RFD4-Proteína**](https://corollary-labs.com/models/rfd4-proteina) | Baker Lab / UW IPD × NVIDIA | Designs a protein's sequence and all-atom structure together, conditioned on a target, motif, ligand or length. | BSD-3-Clause | ✅ Permitted |
| [**SaProt**](https://corollary-labs.com/models/saprot) | Su et al., Westlake University | A structure-aware protein language model predicting variant effects and generating embeddings using 3Di tokens. | MIT | ✅ Permitted |

[Compare all 12 and how to choose between them →](https://corollary-labs.com/run/protein-design)

### Protein language models

9 run online; 7 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**ESM2-3B**](https://corollary-labs.com/models/esm2-3b) | Meta FAIR | A 3-billion-parameter protein language model generating 1,280-dimensional sequence embeddings. | MIT | ✅ Permitted |
| [**ESM2-650M**](https://corollary-labs.com/models/esm2-650m) | Meta FAIR | Generates 1,280-dimensional embeddings and masked residue predictions from protein sequences. | MIT | ✅ Permitted |
| [**ProGen2**](https://corollary-labs.com/models/progen2) | Salesforce Research | Generates protein and antibody sequences conditionally using autoregressive language modelling. | BSD-3-Clause | ✅ Permitted |
| [**esm2 t6 8M general binding sites v2**](https://corollary-labs.com/models/amelieschreiber-esm2-t6-8m-general-binding-sites-v2) | AmelieSchreiber | A fine-tuned ESM-2 model predicting general binding sites in proteins directly from amino acid sequence. | MIT | ✅ Permitted |
| [**esm2 t6 8M UR50D-finetuned-secondary-structure**](https://corollary-labs.com/models/amelieschreiber-esm2-t6-8m-ur50d-finetuned-secondary-structu) | AmelieSchreiber | A fine-tuned ESM-2 protein language model classifying amino acids into secondary structure states. | MIT | ✅ Permitted |
| [**ESMC 300M**](https://corollary-labs.com/models/biohub-esmc-300m) | biohub | A 300M-parameter protein language model for sequence embedding, masked language modelling, and classification. | See model card | ⚠️ Check the licence |
| [**ESMC 600M**](https://corollary-labs.com/models/biohub-esmc-600m) | biohub | A 600M-parameter protein language model providing sequence embeddings and masked language modelling. | See model card | ⚠️ Check the licence |
| [**ESMC 6B**](https://corollary-labs.com/models/biohub-esmc-6b) | biohub | A 6-billion-parameter protein language model producing sequence representations and masked residue predictions. | See model card | ⚠️ Check the licence |
| [**SaProt**](https://corollary-labs.com/models/saprot) | Su et al., Westlake University | A structure-aware protein language model predicting variant effects and generating embeddings using 3Di tokens. | MIT | ✅ Permitted |

[Compare all 16 and how to choose between them →](https://corollary-labs.com/run/protein-language-models)

### Molecular docking and binding affinity

5 run online; 9 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**Boltz-2**](https://corollary-labs.com/models/boltz-2) | MIT × Recursion | Predicts 3D complex structures and binding affinities for protein-ligand pairs in a single forward pass. | MIT | ✅ Permitted |
| [**DiffDock**](https://corollary-labs.com/models/diffdock) | MIT / Barzilay Lab | Diffusion-based generative model predicting 3D poses of small-molecule ligands bound to proteins. | MIT | ✅ Permitted |
| [**AutoDock Vina**](https://corollary-labs.com/models/autodock-vina) | Scripps Research | Predicts small-molecule binding poses and affinity scores against protein structures. | Apache-2.0 | ✅ Permitted |
| [**MAMMAL**](https://corollary-labs.com/models/mammal) | IBM Research | A biomedical foundation model predicting binding affinity, blood–brain barrier permeability, and solubility. | Apache-2.0 | ⚠️ Check the licence |
| [**SMINA**](https://corollary-labs.com/models/smina) | Koes Lab | A molecular docking tool optimised for fragment-sized ligands and custom scoring functions. | Apache-2.0 | ✅ Permitted |

[Compare all 14 and how to choose between them →](https://corollary-labs.com/run/molecular-docking)

### Antibody design and analysis

8 run online; 3 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**ProGen2**](https://corollary-labs.com/models/progen2) | Salesforce Research | Generates protein and antibody sequences conditionally using autoregressive language modelling. | BSD-3-Clause | ✅ Permitted |
| [**AbLang2**](https://corollary-labs.com/models/ablang2) | Oxford Protein Informatics Group | An antibody language model for generating paired-chain sequence embeddings and guiding CDR design. | BSD-3-Clause | ✅ Permitted |
| [**ANARCI**](https://corollary-labs.com/models/anarci) | Oxford Protein Informatics Group | Numbers antibody sequences and annotates framework and CDR regions across multiple numbering schemes. | BSD-3-Clause | ✅ Permitted |
| [**AntiFold**](https://corollary-labs.com/models/antifold) | Hummer et al., DTU | An antibody inverse folding model that designs CDR sequences tailored to antibody backbone frameworks. | BSD-3-Clause | ✅ Permitted |
| [**ImmuneBuilder**](https://corollary-labs.com/models/immunebuilder) | Oxford Protein Informatics Group | Fast structure prediction for antibodies, nanobodies, and T-cell receptors across full repertoires. | BSD-3-Clause | ✅ Permitted |
| [**MAMMAL solubility**](https://corollary-labs.com/models/proteinsol) | IBM Research | Binary protein solubility classification directly from amino-acid sequences. | Apache-2.0 | ✅ Permitted |
| [**p-IgGen**](https://corollary-labs.com/models/opig-p-iggen) | opig | An autoregressive protein language model for designing diverse paired antibody heavy and light chain sequences. | See model card | ⚠️ Check the licence |
| [**Sapiens**](https://corollary-labs.com/models/sapiens) | AstraZeneca / Prihoda et al. | Germline-guided antibody humanisation tool proposing mutations that increase humanness while preserving affinity. | BSD-3-Clause | ✅ Permitted |

[Compare all 11 and how to choose between them →](https://corollary-labs.com/run/antibody-design)

### DNA and genomics models

20 run online; 14 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**Evo 2**](https://corollary-labs.com/models/evo2) | Arc Institute / Stanford | A genome-scale foundation model for nucleotide sequence generation, variant effect scoring, and genome modelling. | Apache-2.0 | ⚠️ Check the licence |
| [**Nucleotide Transformer v2**](https://corollary-labs.com/models/nucleotide-transformer) | InstaDeep / Wellcome Sanger | A DNA foundation model that generates nucleotide sequence representations for regulatory element and variant analysis. | CC-BY-NC-SA-4.0 | 🚫 Non-commercial only |
| [**Carbon-3B**](https://corollary-labs.com/models/huggingfacebio-carbon-3b) | HuggingFaceBio | A 3-billion-parameter autoregressive DNA foundation model for sequence generation and variant-effect prediction. | See model card | ⚠️ Check the licence |
| [**Carbon-500M**](https://corollary-labs.com/models/huggingfacebio-carbon-500m) | HuggingFaceBio | A 500M-parameter autoregressive DNA language model designed primarily as a draft model for speculative decoding. | See model card | ⚠️ Check the licence |
| [**Carbon-8B**](https://corollary-labs.com/models/huggingfacebio-carbon-8b) | HuggingFaceBio | An 8B-parameter autoregressive DNA model for genomic prediction, generation, and long-context sequence retrieval. | See model card | ⚠️ Check the licence |
| [**Carbon-A**](https://corollary-labs.com/models/carbon-a) | Hugging Face, from GENERanno (Gener Team) | Predicts eukaryotic protein-coding gene structures and per-gene confidence scores directly from genomic DNA. | Apache-2.0 | ✅ Permitted |
| [**Carbon-X**](https://corollary-labs.com/models/carbon-x) | Hugging Face, Zhongguancun Academy and TIGEM | A 14.8B language model that answers natural-language questions about DNA sequences and predicts variant effects. | Apache-2.0 | ✅ Permitted |
| [**ChatNT**](https://corollary-labs.com/models/instadeepai-chatnt) | InstaDeepAI | Conversational model answering natural-language queries for DNA, RNA, and protein sequence tasks. | See model card | ⚠️ Check the licence |
| [**CodonTransformer**](https://corollary-labs.com/models/adibvafa-codontransformer) | adibvafa | A neural network that converts protein sequences into organism-specific optimised DNA sequences. | Apache-2.0 | ✅ Permitted |
| [**Enformer**](https://corollary-labs.com/models/enformer) | DeepMind | Predicts gene expression and regulatory tracks across long genomic windows to assess variant effects. | Apache-2.0 | ✅ Permitted |
| [**GENA-LM BERT base (T2T)**](https://corollary-labs.com/models/airi-institute-gena-lm-bert-base-t2t) | AIRI-Institute | A BERT-base genomic foundation model trained on T2T human assemblies for masked DNA sequence understanding. | See model card | ⚠️ Check the licence |
| [**GENA-LM BERT large (T2T)**](https://corollary-labs.com/models/airi-institute-gena-lm-bert-large-t2t) | AIRI-Institute | Genomic foundation model based on BERT large, trained on the T2T human genome assembly for sequence analysis. | See model card | ⚠️ Check the licence |
| [**Genos 1.2B**](https://corollary-labs.com/models/zhejianglab-genos-1-2b) | ZhejiangLab | A 1.2-billion-parameter genomic foundation model for high-efficiency sequence analysis and prediction tasks. | See model card | ⚠️ Check the licence |
| [**gLM2 650M**](https://corollary-labs.com/models/tattabio-glm2-650m) | tattabio | A 650M-parameter genomic foundation model encoding contigs with both amino acid and nucleotide tokens. | See model card | ⚠️ Check the licence |
| [**human gpt2-v1**](https://corollary-labs.com/models/dnagpt-human-gpt2-v1) | dnagpt | A GPT-2 DNA language model trained on the human T2T genome assembly for sequence feature extraction. | Apache-2.0 | ✅ Permitted |
| [**MarinDNA m5.1 1B base model**](https://corollary-labs.com/models/marin-dna-marin-dna-exp135-m5-1) | marin-dna | A 1.12-billion-parameter causal language model for DNA sequence generation and variant effect prediction. | See model card | ⚠️ Check the licence |
| [**ModernGENA base**](https://corollary-labs.com/models/airi-institute-moderngena-base) | AIRI-Institute | A 377M-parameter ModernBERT DNA foundation model for genomic sequence modelling and downstream analysis tasks. | See model card | ⚠️ Check the licence |
| [**ModernGENA large**](https://corollary-labs.com/models/airi-institute-moderngena-large) | AIRI-Institute | A 377M-parameter ModernBERT foundation model for vertebrate DNA sequence modelling and masked sequence prediction. | See model card | ⚠️ Check the licence |
| [**Nucleotide Transformer 2.5B**](https://corollary-labs.com/models/instadeepai-nucleotide-transformer-2-5b-multi-species) | InstaDeepAI | A 2.5B-parameter DNA language model trained across 850 species genomes for molecular phenotype prediction. | See model card | ⚠️ Check the licence |
| [**OneGenome-Rice**](https://corollary-labs.com/models/zhejianglab-onegenome-rice) | ZhejiangLab | A genomic foundation model analysing long DNA sequences for rice functional genomics and precision breeding. | See model card | ⚠️ Check the licence |

[Compare all 34 and how to choose between them →](https://corollary-labs.com/run/dna-genomics-models)

### Single-cell foundation models

5 run online; 17 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**C2S-Pythia-410m-cell-type-conditioned-cell-generation**](https://corollary-labs.com/models/vandijklab-c2s-pythia-410m-cell-type-conditioned-cell-genera) | vandijklab | Generates synthetic single-cell gene expression profiles conditioned on specified cell types using Cell2Sentence. | CC BY 4.0 | ✅ Permitted |
| [**C2S-Pythia-410m-cell-type-prediction**](https://corollary-labs.com/models/vandijklab-c2s-pythia-410m-cell-type-prediction) | vandijklab | A 410-million-parameter language model for cell type prediction from single-cell RNA sequencing data. | CC BY 4.0 | ✅ Permitted |
| [**C2S-Pythia-410m-diverse-single-and-multi-cell-tasks**](https://corollary-labs.com/models/vandijklab-c2s-pythia-410m-diverse-single-and-multi-cell-tas) | vandijklab | A language model trained on single-cell RNA sequencing data for single- and multi-cell biological tasks. | CC BY 4.0 | ✅ Permitted |
| [**C2S-Scale-Pythia-1b-pt**](https://corollary-labs.com/models/vandijklab-c2s-scale-pythia-1b-pt) | vandijklab | A 1-billion-parameter language model for single-cell transcriptomics using Cell2Sentence representations. | CC BY 4.0 | ✅ Permitted |
| [**CellGemma (E4B)**](https://corollary-labs.com/models/cellgemma) | Google DeepMind, with the University of Pennsylvania | Predict which genes go up or down, and by how much, when a cell is treated with a drug or has a gene knocked down. | Apache-2.0 | ✅ Permitted |

[Compare all 22 and how to choose between them →](https://corollary-labs.com/run/single-cell-models)

### Chemistry and ADMET prediction

17 run online; 24 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**Molecular Property Calculator**](https://corollary-labs.com/models/molecule-properties) | Corollary Labs | Computes physicochemical descriptors and druglikeness rule compliance for small molecules from SMILES strings. | MIT | ✅ Permitted |
| [**MolFormer**](https://corollary-labs.com/models/molformer) | IBM Research | A chemical language transformer that extracts molecular embeddings from SMILES strings for property prediction. | Apache-2.0 | ✅ Permitted |
| [**MolMIM**](https://corollary-labs.com/models/molmim) | NVIDIA BioNeMo | MolMIM generates and optimises small molecules toward target properties using a smooth latent space. | Apache-2.0 | ✅ Permitted |
| [**ADMET-AI**](https://corollary-labs.com/models/admetlab3) | Swanson et al., Stanford | Predicts 52 small-molecule ADMET endpoints simultaneously using Chemprop D-MPNN ensembles. | MIT | ✅ Permitted |
| [**Chemprop D-MPNN — toxicity panel**](https://corollary-labs.com/models/dmpnn) | Swanson et al., Stanford · Chemprop, MIT | Predicts small-molecule toxicity endpoints and structural alerts from chemical structures. | MIT | ✅ Permitted |
| [**ether0**](https://corollary-labs.com/models/futurehouse-ether0) | futurehouse | A 24-billion parameter language model that reasons in English to design and modify molecular structures as SMILES. | See model card | ⚠️ Check the licence |
| [**gpt2 zinc 87m**](https://corollary-labs.com/models/entropy-gpt2-zinc-87m) | entropy | An 87-million-parameter autoregressive language model for generating druglike SMILES strings and molecular embeddings. | MIT | ✅ Permitted |
| [**MAMMAL**](https://corollary-labs.com/models/mammal) | IBM Research | A biomedical foundation model predicting binding affinity, blood–brain barrier permeability, and solubility. | Apache-2.0 | ⚠️ Check the licence |
| [**MIST 1.8B base**](https://corollary-labs.com/models/mist-models-mist-1-8b-dh61satt) | mist-models | A 1.8-billion-parameter foundation model using masked language modelling on molecular SMILES for chemistry prediction. | See model card | ⚠️ Check the licence |
| [**MIST 28M base**](https://corollary-labs.com/models/mist-models-mist-28m-ti624ev1) | mist-models | A 28M-parameter molecular language model pretrained on SMILES strings for molecular property prediction. | See model card | ⚠️ Check the licence |
| [**MIST mixtures**](https://corollary-labs.com/models/mist-models-mist-mixtures-zffffbex) | mist-models | Predicts thermodynamic excess properties and mixing behaviour of binary chemical mixtures from molecular SMILES. | See model card | ⚠️ Check the licence |
| [**Mistral-Chem-v1-417M**](https://corollary-labs.com/models/raphaelmourad-mistral-chem-v1-417m) | RaphaelMourad | A 417-million-parameter generative language model pretrained on PubChem SMILES strings for molecular chemistry. | Apache-2.0 | ✅ Permitted |
| [**MolEditAgent-7B**](https://corollary-labs.com/models/little1d-moleditagent-7b) | little1d | A 7-billion-parameter language model for tool-augmented molecular editing within an agentic loop. | Apache-2.0 | ✅ Permitted |
| [**PolymerGenerationPretrainedModel**](https://corollary-labs.com/models/hkqiu-polymergenerationpretrainedmodel) | hkqiu | A pretrained language model that generates polymer structures from fifteen specified chemical properties. | Apache-2.0 | ✅ Permitted |
| [**Reaction prediction and fingerprints**](https://corollary-labs.com/models/rxnfp) | Sagawa & Kaneko · IBM RXN | Predicts forward reactions and retrosynthetic routes for small molecules, and generates reaction fingerprints. | MIT | ✅ Permitted |
| [**RetroChimera**](https://corollary-labs.com/models/retrochimera) | Microsoft Research AI for Science | Proposes ranked one-step retrosynthetic disconnections for target molecules using an ensemble of two distinct models. | MIT code / MIT weights | ✅ Permitted |
| [**ShEPhERD-2**](https://corollary-labs.com/models/shepherd-2) | Coley Research Group, MIT | A 3D diffusion model that designs bioisosteric small molecules from surface interaction profiles. | MIT code / MIT weights | ✅ Permitted |

[Compare all 41 and how to choose between them →](https://corollary-labs.com/run/chemistry-admet)

### Molecular simulation and materials

10 run online; 20 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**AIMNet2 (B97-3c, 2025)**](https://corollary-labs.com/models/isayevlab-aimnet2-2025) | isayevlab | A neural network interatomic potential calculating molecular energies, forces, and charges at the B97-3c level. | See model card | ⚠️ Check the licence |
| [**AIMNet2 ωB97M-D3**](https://corollary-labs.com/models/isayevlab-aimnet2-wb97m-d3) | isayevlab | Neural network interatomic potential trained at the ωB97M-D3 level of theory for fast molecular simulations. | See model card | ⚠️ Check the licence |
| [**AIMNet2-NSE**](https://corollary-labs.com/models/isayevlab-aimnet2-nse) | isayevlab | A neural network interatomic potential for open-shell chemistry, radicals and non-singlet molecular states. | See model card | ⚠️ Check the licence |
| [**AIMNet2-Pd**](https://corollary-labs.com/models/isayevlab-aimnet2-pd) | isayevlab | A neural network interatomic potential predicting energies, forces, and charges for palladium-containing systems. | See model card | ⚠️ Check the licence |
| [**AIMNet2-rxn**](https://corollary-labs.com/models/isayevlab-aimnet2-rxn) | isayevlab | A neural-network interatomic potential for predicting energies, forces, and pathways in organic chemical reactions. | See model card | ⚠️ Check the licence |
| [**MACE-MP-0**](https://corollary-labs.com/models/mace-foundations-mace-mp-0) | mace-foundations | An equivariant message-passing potential trained on the Materials Project for inorganic crystal simulation. | See model card | ⚠️ Check the licence |
| [**MACE-MPA-0**](https://corollary-labs.com/models/mace-foundations-mace-mpa-0) | mace-foundations | MACE foundation model predicting energy, forces, and charges for inorganic materials and molecules. | See model card | ⚠️ Check the licence |
| [**OpenMM**](https://corollary-labs.com/models/openmm) | Chodera Lab / Stanford | GPU-native molecular dynamics simulation engine with a scriptable Python API for biomolecular systems. | MIT | ✅ Permitted |
| [**OpenMM polymer chain MD**](https://corollary-labs.com/models/openmm-polymer) | Open Force Field Initiative, with OpenMM | Single-chain molecular dynamics of a synthetic polymer, built from its repeat unit. | MIT | ✅ Permitted |
| [**Zatom-2**](https://corollary-labs.com/models/zatom-2) | Berkeley Lab, Cambridge and collaborators | Unified atomistic model generating 3D molecules, materials, and proteins with energy and force predictions. | BSD-3-Clause code / MIT weights | ✅ Permitted |

[Compare all 30 and how to choose between them →](https://corollary-labs.com/run/molecular-simulation)

### Pathology and medical imaging

2 run online; 17 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**HuatuoGPT-Vision 7B**](https://corollary-labs.com/models/freedomintelligence-huatuogpt-vision-7b) | FreedomIntelligence | A multimodal medical model that answers clinical questions across radiology, pathology, and dermatology imagery. | See model card | ⚠️ Check the licence |
| [**MedSAM**](https://corollary-labs.com/models/wanglab-medsam-vit-base) | Wang Lab, University of Toronto | A promptable medical image segmentation model fine-tuned on CT, MRI, X-ray, ultrasound, and histology data. | Apache-2.0 | ✅ Permitted |

[Compare all 19 and how to choose between them →](https://corollary-labs.com/run/pathology-medical-imaging)

### Biomedical language models

43 run online; 21 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**PaperQA2 (Crow)**](https://corollary-labs.com/models/paperqa2) | FutureHouse | Grounded retrieval-augmented generation agent that answers scientific queries using cited literature. | Apache-2.0 | ✅ Permitted |
| [**BioMedGPT-R1**](https://corollary-labs.com/models/biomedgpt-r1) | PharMolix / OpenBioMed | A biomedical language model providing chain-of-thought reasoning over text, small molecules, and protein sequences. | Apache-2.0 | ✅ Permitted |
| [**BiomedNLP-PubMedBERT-ProteinStructure-NER-v1.2**](https://corollary-labs.com/models/pdbeurope-biomednlp-pubmedbert-proteinstructure-ner-v1-2) | PDBEurope | Named entity recognition model identifying protein structure features and residues in biomedical literature. | MIT | ✅ Permitted |
| [**BiomedNLP-PubMedBERT-ProteinStructure-NER-v2.1**](https://corollary-labs.com/models/pdbeurope-biomednlp-pubmedbert-proteinstructure-ner-v2-1) | PDBEurope | Named entity recognition model tagging protein structure and residue entities in biomedical text. | MIT | ✅ Permitted |
| [**BiomedNLP-PubMedBERT-ProteinStructure-NER-v3.1**](https://corollary-labs.com/models/pdbeurope-biomednlp-pubmedbert-proteinstructure-ner-v3-1) | PDBEurope | A biomedical transformer for named entity recognition of protein structure and functional residue terms in text. | MIT | ✅ Permitted |
| [**BioMistral-7B**](https://corollary-labs.com/models/biomistral-biomistral-7b) | BioMistral | An open-source language model adapted from Mistral 7B for biomedical text generation and question answering. | Apache-2.0 | ✅ Permitted |
| [**BioMistral-7B-DARE**](https://corollary-labs.com/models/biomistral-biomistral-7b-dare) | BioMistral | A 7B biomedical language model merged using DARE-TIES for medical question answering and text generation research. | Apache-2.0 | ✅ Permitted |
| [**BioReason-Pro RL**](https://corollary-labs.com/models/wanglab-bioreason-pro-rl) | wanglab | A reinforcement-learning-tuned language model for biological reasoning and protein function prediction. | See model card | ⚠️ Check the licence |
| [**BioReason-Pro SFT**](https://corollary-labs.com/models/wanglab-bioreason-pro-sft) | wanglab | Multimodal reasoning model for protein function prediction with structured chain-of-thought rationales. | See model card | ⚠️ Check the licence |
| [**bsc-bio-ehr-es-meddocan**](https://corollary-labs.com/models/iic-bsc-bio-ehr-es-meddocan) | IIC | Spanish clinical token-classification model fine-tuned on the MEDDOCAN dataset, based on bsc-bio-ehr-es. | Apache-2.0 | ✅ Permitted |
| [**bsc-bio-ehr-es-pharmaconer**](https://corollary-labs.com/models/plantl-gob-es-bsc-bio-ehr-es-pharmaconer) | PlanTL-GOB-ES | A Spanish biomedical RoBERTa model fine-tuned for extracting substances, compounds, and proteins from clinical text. | Apache-2.0 | ✅ Permitted |
| [**ChatNT**](https://corollary-labs.com/models/instadeepai-chatnt) | InstaDeepAI | Conversational model answering natural-language queries for DNA, RNA, and protein sequence tasks. | See model card | ⚠️ Check the licence |
| [**clinical trial stop reasons**](https://corollary-labs.com/models/opentargets-clinical-trial-stop-reasons) | opentargets | A BERT-based classifier categorising free-text reasons for early clinical trial termination. | Apache-2.0 | ✅ Permitted |
| [**DoctoBERT-fr-base**](https://corollary-labs.com/models/doctolib-lab-doctobert-fr-base) | doctolib-lab | A 111M-parameter French RoBERTa encoder pretrained for biomedical and clinical text processing. | See model card | ⚠️ Check the licence |
| [**DoctoModernBERT-fr-base**](https://corollary-labs.com/models/doctolib-lab-doctomodernbert-fr-base) | doctolib-lab | A 149M-parameter French biomedical encoder with an 8,192-token context window for clinical NLP and token classification. | See model card | ⚠️ Check the licence |
| [**Hiro-Pharma**](https://corollary-labs.com/models/patsnap-hiro-pharma) | PatSnap | A 7-billion-parameter language model for biomedical dialogue, text summarisation, and literature exploration. | Apache-2.0 | ✅ Permitted |
| [**KBioXLM**](https://corollary-labs.com/models/ngwlh-kbioxlm) | ngwlh | Multilingual biomedical language model for cross-lingual entity recognition, relation extraction, and classification. | Apache-2.0 | ✅ Permitted |
| [**mdeberta-v3-base-pharmaconer**](https://corollary-labs.com/models/iic-mdeberta-v3-base-pharmaconer) | IIC | A Spanish clinical language model fine-tuned for pharmaceutical and biomedical named entity recognition. | MIT | ✅ Permitted |
| [**Medical-NER**](https://corollary-labs.com/models/blaze999-medical-ner) | blaze999 | Token classification model fine-tuned on PubMed text to identify 41 medical entity categories. | MIT | ✅ Permitted |
| [**medner-tr**](https://corollary-labs.com/models/tugrulkaya-medner-tr) | tugrulkaya | A BERT-based named entity recognition model identifying five key medical entity categories in Turkish clinical texts. | MIT | ✅ Permitted |
| [**OpenMed AnatomyDetect**](https://corollary-labs.com/models/openmed-openmed-ner-anatomydetect-electramed-109m) | OpenMed | A 109M-parameter transformer for detecting anatomical structures, body parts, and tissues in biomedical text. | See model card | ⚠️ Check the licence |
| [**OpenMed BloodCancerDetect**](https://corollary-labs.com/models/openmed-openmed-ner-bloodcancerdetect-tinymed-65m) | OpenMed | A compact 65M-parameter model that tags cell-line names in biomedical text. | See model card | ⚠️ Check the licence |
| [**OpenMed ChemicalDetect**](https://corollary-labs.com/models/openmed-openmed-ner-chemicaldetect-modernmed-149m) | OpenMed | A 149M-parameter transformer for detecting chemical compounds and drug names in biomedical and clinical text. | See model card | ⚠️ Check the licence |
| [**OpenMed DiseaseDetect**](https://corollary-labs.com/models/openmed-openmed-ner-diseasedetect-biomed-335m) | OpenMed | A biomedical transformer for detecting disease names and medical conditions in scientific and clinical text. | See model card | ⚠️ Check the licence |
| [**OpenMed DNADetect**](https://corollary-labs.com/models/openmed-openmed-ner-dnadetect-supermedical-125m) | OpenMed | A 125M-parameter RoBERTa model for extracting DNA, RNA, protein, cell line, and cell type entities from biomedical text. | See model card | ⚠️ Check the licence |
| [**OpenMed GenomeDetect**](https://corollary-labs.com/models/openmed-openmed-ner-genomedetect-modernmed-149m) | OpenMed | A 149M-parameter ModernBERT model for extracting gene and protein entity mentions from English biomedical text. | See model card | ⚠️ Check the licence |
| [**OpenMed GenomicDetect**](https://corollary-labs.com/models/openmed-openmed-ner-genomicdetect-pubmed-335m) | OpenMed | Identifies and extracts genomic and cell-line entity mentions from biomedical literature and clinical texts. | See model card | ⚠️ Check the licence |
| [**OpenMed OncologyDetect**](https://corollary-labs.com/models/openmed-openmed-ner-oncologydetect-multimed-568m) | OpenMed | A biomedical transformer for named entity recognition of cancer genetics and anatomical entities in text. | See model card | ⚠️ Check the licence |
| [**OpenMed OrganismDetect**](https://corollary-labs.com/models/openmed-openmed-ner-organismdetect-tinymed-82m) | OpenMed | A compact biomedical transformer model for detecting species and organism mentions in scientific literature. | See model card | ⚠️ Check the licence |
| [**OpenMed PharmaDetect**](https://corollary-labs.com/models/openmed-openmed-ner-pharmadetect-superclinical-434m) | OpenMed | A transformer model for identifying and extracting chemical and drug entities from biomedical and clinical text. | See model card | ⚠️ Check the licence |
| [**OpenMed ProteinDetect**](https://corollary-labs.com/models/openmed-openmed-ner-proteindetect-superclinical-141m) | OpenMed | A 141M-parameter DeBERTa model that identifies proteins, complexes, and variants in biomedical literature and clinical text. | See model card | ⚠️ Check the licence |
| [**OpenMed SpeciesDetect**](https://corollary-labs.com/models/openmed-openmed-ner-speciesdetect-electramed-109m) | OpenMed | A 109M-parameter transformer for detecting species and organism names in biomedical literature and clinical texts. | See model card | ⚠️ Check the licence |
| [**OpenMed-PII-BiomedELECTRA-Large-335M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-biomedelectra-large-335m-v1) | OpenMed | A 335-million-parameter token classification model for detecting personally identifiable information in English text. | Apache-2.0 | ✅ Permitted |
| [**OpenMed-PII-QwenMed-XLarge-600M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-qwenmed-xlarge-600m-v1) | OpenMed | A 600M parameter token classification model for detecting personally identifiable information across 54 entity types. | Apache-2.0 | ✅ Permitted |
| [**OpenMed-PII-SuperClinical-Base-184M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-superclinical-base-184m-v1) | OpenMed | A 184M-parameter DeBERTa-v2 model for detecting personally identifiable information in clinical and general text. | Apache-2.0 | ✅ Permitted |
| [**OpenMed-PII-SuperClinical-Large-434M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-superclinical-large-434m-v1) | OpenMed | A 434M DeBERTa model that identifies and classifies 54 personally identifiable information entity types in text. | Apache-2.0 | ✅ Permitted |
| [**OpenMed-PII-SuperClinical-Small-44M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-superclinical-small-44m-v1) | OpenMed | A 44M-parameter DeBERTa-v3 model fine-tuned to detect 54 types of personally identifiable information in English text. | Apache-2.0 | ✅ Permitted |
| [**OpenMed-PII-SuperMedical-Large-355M-v1**](https://corollary-labs.com/models/openmed-openmed-pii-supermedical-large-355m-v1) | OpenMed | A 355M-parameter RoBERTa model for detecting personally identifiable information and medical identifiers in text. | Apache-2.0 | ✅ Permitted |
| [**qwen3-8b-medical**](https://corollary-labs.com/models/lgsantini1-qwen3-8b-medical) | lgsantini1 | A fine-tuned 8-billion-parameter language model for medical and biomedical question answering. | Apache-2.0 | ✅ Permitted |
| [**roberta-base-biomedical-clinical-es**](https://corollary-labs.com/models/plantl-gob-es-roberta-base-biomedical-clinical-es) | PlanTL-GOB-ES | Spanish RoBERTa model pretrained on biomedical literature and clinical notes for masked token prediction. | Apache-2.0 | ✅ Permitted |
| [**roberta-base-biomedical-es**](https://corollary-labs.com/models/plantl-gob-es-roberta-base-biomedical-es) | PlanTL-GOB-ES | A Spanish RoBERTa language model pretrained on biomedical text for masked language modelling and fine-tuning. | Apache-2.0 | ✅ Permitted |
| [**roberta-large-bne-pharmaconer**](https://corollary-labs.com/models/iic-roberta-large-bne-pharmaconer) | IIC | A Spanish clinical transformer model fine-tuned for token classification on the PharmaCoNER dataset. | Apache-2.0 | ✅ Permitted |
| [**Spanish disease finder**](https://corollary-labs.com/models/chizhikchi-spanish-disease-finder) | chizhikchi | A RoBERTa model detecting disease mentions in Spanish clinical texts via sentence-level named entity recognition. | CC BY 4.0 | ✅ Permitted |

[Compare all 64 and how to choose between them →](https://corollary-labs.com/run/biomedical-language-models)

### Weather, climate and Earth observation

10 run online; 15 more are listed for reference on the comparison page.

| Model | By | What it does | Licence | Commercial use |
|---|---|---|---|---|
| [**AIFS ENS 1.0**](https://corollary-labs.com/models/ecmwf-aifs-ens-1-0) | ECMWF | A probabilistic data-driven weather forecasting model for upper-air, surface variables and cyclone tracks. | CC BY 4.0 | ✅ Permitted |
| [**AIFS ENS 2.0**](https://corollary-labs.com/models/ecmwf-aifs-ens-2-0) | ECMWF | A data-driven medium-range probabilistic weather forecasting model generating global ensemble forecasts. | CC BY 4.0 | ✅ Permitted |
| [**AIFS Single 0.2.1**](https://corollary-labs.com/models/ecmwf-aifs-single-0-2-1) | ECMWF | A data-driven medium-range global weather forecasting model developed by ECMWF. | CC BY 4.0 | ✅ Permitted |
| [**AIFS Single 1.0**](https://corollary-labs.com/models/ecmwf-aifs-single-1-0) | ECMWF | A data-driven weather forecasting model by ECMWF for deterministic global predictions. | CC BY 4.0 | ✅ Permitted |
| [**AIFS Single 1.1**](https://corollary-labs.com/models/ecmwf-aifs-single-1-1) | ECMWF | A data-driven medium-range weather forecasting model producing 6-hour interval atmospheric and surface predictions. | CC BY 4.0 | ✅ Permitted |
| [**AIFS Single 2.0**](https://corollary-labs.com/models/ecmwf-aifs-single-2-0) | ECMWF | A data-driven medium-range weather model by ECMWF providing deterministic 15-day global atmospheric and wave forecasts. | CC BY 4.0 | ✅ Permitted |
| [**distilroberta-base-climate-d-s**](https://corollary-labs.com/models/climatebert-distilroberta-base-climate-d-s) | climatebert | A DistilRoBERTa language model adapted to climate-related text using diversity- and similarity-based sample selection. | Apache-2.0 | ✅ Permitted |
| [**distilroberta-base-climate-f**](https://corollary-labs.com/models/climatebert-distilroberta-base-climate-f) | climatebert | A DistilRoBERTa language model domain-adapted on climate-related research abstracts, news, and corporate reports. | Apache-2.0 | ✅ Permitted |
| [**Indus SDE v0.2**](https://corollary-labs.com/models/nasa-impact-indus-sde-v0-2) | nasa-impact | A 125M-parameter masked language model for extracting scientific concepts from Earth and atmospheric science texts. | See model card | ⚠️ Check the licence |
| [**OlmoEarth**](https://corollary-labs.com/models/olmoearth) | Allen Institute for AI (Ai2) | A lightweight vision transformer for remote sensing analysis across Sentinel and Landsat satellite imagery. | OlmoEarth Artifact License | ✅ Permitted |

[Compare all 25 and how to choose between them →](https://corollary-labs.com/run/earth-climate-models)

### Genome assembly and quality

5 programs and tools the research agent runs for you.

| Program | What it is |
|---|---|
| [**BUSCO**](https://corollary-labs.com/tools/busco) | Assesses completeness of genome assemblies, gene sets, and transcriptomes using universal single-copy orthologs. |
| [**MaSuRCA**](https://corollary-labs.com/tools/masurca) | Assembles genomes from short Illumina reads, alone or combined with long reads, using super-reads. |
| [**MetaCAT**](https://corollary-labs.com/tools/metacat) | Bins metagenome assemblies into genomes using coverage and composition, and links them with host traits. |
| [**SCiMS**](https://corollary-labs.com/tools/scims) | Infers host chromosomal sex from sparse host reads in metagenomic sequencing data for XY and ZW species. |
| [**mitochondria-simulator**](https://corollary-labs.com/tools/mitochondria-simulator) | Simulates Illumina or PacBio reads from a mitochondrial genome with chloroplast and nuclear contamination, then assembles them, to find the depth and assembler that recover it. |

[How to choose between them →](https://corollary-labs.com/run/genome-assembly-tools)

### Phage and virus genomics

6 programs and tools the research agent runs for you.

| Program | What it is |
|---|---|
| [**geNomad**](https://corollary-labs.com/tools/genomad) | Identifies plasmids and viruses in sequencing data, predicts proviruses, and assigns viral taxonomy. |
| [**CheckV**](https://corollary-labs.com/tools/checkv) | A command-line pipeline for assessing the completeness, contamination, and quality of viral genomes from metagenomes. |
| [**Pharokka**](https://corollary-labs.com/tools/pharokka) | Rapid, standardised genome annotation pipeline for bacteriophage isolates and metaviromes. |
| [**BACPHLIP**](https://corollary-labs.com/tools/bacphlip) | Predicts whether a bacteriophage genome represents a temperate or virulent lifestyle using conserved protein domains. |
| [**taxmyPHAGE**](https://corollary-labs.com/tools/taxmyphage) | Classifies complete dsDNA bacteriophage genomes to genus and species following official ICTV guidelines. |
| [**RdRpCATCH**](https://corollary-labs.com/tools/rdrpcatch) | Identifies RNA virus RNA-dependent RNA polymerase sequences using aggregated profile hidden Markov models. |

[How to choose between them →](https://corollary-labs.com/run/phage-virus-tools)

### CRISPR analysis

4 programs and tools the research agent runs for you.

| Program | What it is |
|---|---|
| [**MinCED**](https://corollary-labs.com/tools/minced) | Identifies CRISPR arrays in complete genomes and assembled metagenomic contigs. |
| [**CRISPRCasFinder**](https://corollary-labs.com/tools/crisprcasfinder) | Identifies CRISPR arrays and neighbouring Cas genes in genome sequences for researchers. |
| [**DeepCRISPR**](https://corollary-labs.com/tools/deepcrispr) | Predicts SpCas9 sgRNA on-target knockout efficacy and off-target cleavage profiles in human genomic sequences. |
| [**MAGeCK**](https://corollary-labs.com/tools/mageck) | Identifies functionally important genes from genome-scale CRISPR-Cas9 knockout screens using sgRNA read counts. |

[How to choose between them →](https://corollary-labs.com/run/crispr-tools)

### Sequence search, alignment and phylogenetics

9 programs and tools the research agent runs for you.

| Program | What it is |
|---|---|
| [**SeqKit**](https://corollary-labs.com/tools/seqkit) | A cross-platform toolkit for fast inspection, filtering, conversion, and analysis of FASTA and FASTQ files. |
| [**BLAST+**](https://corollary-labs.com/tools/blast) | Finds regions of local similarity and calculates statistical significance across nucleotide and protein sequences. |
| [**DIAMOND**](https://corollary-labs.com/tools/diamond) | Accelerated sequence aligner for comparing protein and translated DNA sequences against protein databases. |
| [**MMseqs2**](https://corollary-labs.com/tools/mmseqs2) | Search and cluster massive protein and nucleotide sequence sets across CPUs and GPUs. |
| [**CD-HIT**](https://corollary-labs.com/tools/cd-hit) | Clusters protein and nucleotide sequences by sequence identity to eliminate redundancy. |
| [**MAFFT**](https://corollary-labs.com/tools/mafft) | A multiple sequence alignment program for amino acid or nucleotide sequences. |
| [**MUSCLE**](https://corollary-labs.com/tools/muscle) | Generates multiple sequence alignments for proteins and nucleotides, alongside protein structure alignments. |
| [**FastTree**](https://corollary-labs.com/tools/fasttree) | Infers approximately-maximum-likelihood phylogenetic trees from large alignments. |
| [**IQ-TREE**](https://corollary-labs.com/tools/iqtree) | Infers maximum-likelihood phylogenetic trees with automated model selection and ultrafast branch support. |

[How to choose between them →](https://corollary-labs.com/run/sequence-alignment-tools)

### Sequencing read analysis

11 programs and tools the research agent runs for you.

| Program | What it is |
|---|---|
| [**Rectangle**](https://corollary-labs.com/tools/rectangle) | Estimates cell-type proportions in bulk and spatial transcriptomic data using single-cell RNA sequencing references. |
| [**samtools**](https://corollary-labs.com/tools/samtools) | A command-line toolsuite for reading, writing, sorting, indexing, and viewing SAM, BAM, and CRAM alignment files. |
| [**bcftools**](https://corollary-labs.com/tools/bcftools) | A toolkit to call, filter, merge, query, and summarise genetic variants in VCF, gVCF, and BCF2 files. |
| [**Bowtie 2**](https://corollary-labs.com/tools/bowtie2) | Aligns sequencing reads to long reference genomes using memory-efficient FM indexing. |
| [**BWA**](https://corollary-labs.com/tools/bwa) | A sequence alignment package that maps DNA sequencing reads against large reference genomes using FM-indexing. |
| [**bedtools**](https://corollary-labs.com/tools/bedtools) | A command-line suite for intersecting, merging, and analysing genomic intervals across standard bioinformatics formats. |
| [**MACS3**](https://corollary-labs.com/tools/macs3) | A peak caller identifying enriched genomic regions from bulk and single-cell ChIP-seq, ATAC-seq, and DNA assays. |
| [**HOMER**](https://corollary-labs.com/tools/homer) | Discovers sequence motifs and analyses functional genomics sequencing data such as ChIP-seq and RNA-seq. |
| [**fastp**](https://corollary-labs.com/tools/fastp) | Quality control and preprocessing software that trims, filters and profiles short-read FASTQ sequencing data in one pass. |
| [**Trimmomatic**](https://corollary-labs.com/tools/trimmomatic) | A Java tool for trimming sequencing adapters and low-quality bases from single-end and paired-end Illumina NGS reads. |
| [**featureCounts**](https://corollary-labs.com/tools/featurecounts) | Assigns mapped sequencing reads to genomic features such as genes, exons, and promoters for expression analysis. |

[How to choose between them →](https://corollary-labs.com/run/ngs-analysis-tools)

76 more models that run online sit outside these groups (property-prediction fine-tunes, time-series forecasting, mathematics and others). They are all in [models.md](models.md), marked ▶.

## As data

| File | What is in it |
|---|---|
| [`data/models.csv`](data/models.csv) · [`data/models.json`](data/models.json) | Every model: id, name, developer, one-line summary, licence, commercial use, whether it runs online, tasks, page |
| [`data/tasks.json`](data/tasks.json) | The task groups above and their members |
| [`data/programs.json`](data/programs.json) · [`data/databases.json`](data/databases.json) · [`data/pipelines.json`](data/pipelines.json) · [`data/datasets.json`](data/datasets.json) | The other lists |

```python
import pandas as pd

models = pd.read_csv("https://raw.githubusercontent.com/Corollary-Labs-bio/awesome-ai-for-science/main/data/models.csv")
models[(models.runs_online == "yes") & (models.commercial_use == "permitted")]
```

An AI assistant can read the same catalogue over the Model Context Protocol, with no key: see [corollary-mcp](https://github.com/Corollary-Labs-bio/corollary-mcp).

## Run one from code

The model id is the last part of its page URL. With an [API key](https://corollary-labs.com/developers):

```bash
curl https://corollary-labs.com/api/v1/models/esmfold2/runs \
  -H "Authorization: Bearer $COROLLARY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "inputs": { "sequence": "MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQ" } }'
```

A small Python client and command line are in [corollary-python](https://github.com/Corollary-Labs-bio/corollary-python).

## Something missing or wrong?

[Open an issue](https://github.com/Corollary-Labs-bio/awesome-ai-for-science/issues/new/choose) with the model's repository or paper, or the line that is wrong and a source for the right one. The Markdown here is generated, so a pull request that edits it by hand is overwritten at the next build: fixes go into the catalogue and arrive here from there.

## How this list is made

[`scripts/build.py`](scripts/build.py) reads three public sources, [`llms.txt`](https://corollary-labs.com/llms.txt), [`llms-full.txt`](https://corollary-labs.com/llms-full.txt) and the [MCP server](https://corollary-labs.com/developers/docs/mcp), and writes every file here. A scheduled workflow runs it weekly. The descriptions are written from each model's own documentation and paper.

Corollary is a non-commercial research demonstrator, free to use, operated by Kernel Science SRL. It is not for clinical, diagnostic or safety-critical decisions.

## Licence

The lists and data are under [CC BY 4.0](LICENSE): use them anywhere, with a link back. The build script is under the [MIT licence](LICENSE-CODE). The models, programs, databases and datasets listed belong to their authors and keep their own licences.
