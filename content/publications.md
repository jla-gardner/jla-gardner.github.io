---
title: "Academic work"
math: true
---

## 🙋‍♂️ First Author Works:

### **Synthetic pre-training for neural-network interatomic potentials**

_<u>J. Gardner</u>, K. Baker and V. Deringer_ \
Machine Learning: Science and Technology 2024


🔖[Paper](https://iopscience.iop.org/article/10.1088/2632-2153/ad1626) --- 📝[Pre-print](https://arxiv.org/abs/2307.15714) --- 🤖[Code](https://github.com/jla-gardner/nnp-pre-training/tree/master)

<img align="right" width="400" style="padding: 0 20px" src="/nnp-pre-train-source.svg">

Machine learning (ML) based interatomic potentials have transformed the field of atomistic materials modelling. However, ML potentials depend critically on the quality and quantity of quantum-mechanical reference data with which they are trained, and therefore develop- ing datasets and training pipelines is becoming an increasingly central challenge. Leveraging the idea of “synthetic” (artificial) data that is common in other areas of ML research, we here show that synthetic atomistic data, themselves obtained at scale with an existing ML po- tential, constitute a useful pre-training task for neural-network interatomic potential models. Once pre-trained with a large synthetic dataset, these models can be fine-tuned on a much smaller, quantum-mechanical one, improving numerical accuracy and stability in computa- tional practice. We demonstrate feasibility for a series of equivariant graph-neural-network potentials for carbon, and we carry out initial experiments to test the limits of the approach.

<br>


### **Synthetic data enable experiments in atomistic machine learning**

_<u>J. Gardner</u>, Z. Faure Beaulieu and V. Deringer_ \
Journal of Chemical Physics 2023


🔖[Paper](https://pubs.rsc.org/en/content/articlelanding/2023/dd/d2dd00137c) --- 📝[Pre-print](https://arxiv.org/abs/2211.16443) --- 🤖[Code](https://github.com/jla-gardner/synthetic-fine-tuning-experiments) --- 💿[Data](https://github.com/jla-gardner/carbon-data)

<img align="right" width="400" style="padding: 0 20px" src="/synth-data-paper.svg">

Machine-learning models are increasingly used to predict properties of atoms in chemical systems. There have been major advances in developing descriptors and regression frameworks for this task, typically starting from (relatively) small sets of quantum-mechanical reference data. Larger datasets of this kind are becoming available, but remain expensive to generate. Here we demonstrate the use of a large dataset that we have “synthetically” labelled with per-atom energies from an existing ML potential model. The cheapness of this process, compared to the quantum-mechanical ground truth, allows us to generate millions of datapoints, in turn enabling rapid experimentation with atomistic ML models from the small- to the large-data regime. This approach allows us here to compare regression frameworks in depth, and to explore visualisation based on learned representations. We also show that learning synthetic data labels can be a useful pre-training task for subsequent fine-tuning on small datasets. In the future, we expect that our open-sourced dataset, and similar ones, will be useful in rapidly exploring deep-learning models in the limit of abundant chemical data.

<br>

## 📖 Other Publications:

### **An automated framework for exploring and learning potential-energy surfaces**

_Y. Liu, J. Morrow, C. Ertural, N. Fragapane, <u>J. Gardner</u>, A. Naik, Y. Zhou, J. George, V Deringer_ \
arXiv 2024 (in peer review)

🔖[Pre-print](https://arxiv.org/abs/2412.16736)

Machine learning has become ubiquitous in materials modelling and now routinely enables large-scale atomistic simulations with quantum-mechanical accuracy. However, developing machine-learned interatomic potentials requires high-quality training data, and the manual generation and curation of such data can be a major bottleneck. Here, we introduce an automated framework for the exploration and fitting of potential-energy surfaces, implemented in an openly available software package that we call autoplex (`automatic potential-landscape explorer'). We discuss design choices, particularly the interoperability with existing software architectures, and the ability for the end user to easily use the computational workflows provided. We show wide-ranging capability demonstrations: for the titanium-oxygen system, SiO2, crystalline and liquid water, as well as phase-change memory materials. More generally, our study illustrates how automation can speed up atomistic machine learning -- with a long-term vision of making it a genuine mainstream tool in physics, chemistry, and materials science.

<br>

### **Data as the next challenge in atomistic machine learning**

_C. Ben Mahmoud, <u>J. Gardner</u> and V. Deringer_ \
Nature Computational Science 2024

<img align="right" width="240" style="padding: 0 20px" src="/nature-comms.png">

🔖[Comment](https://www.nature.com/articles/s43588-024-00636-1)

As machine learning models are becoming mainstream tools for molecular and materials research, there is an urgent need to improve the nature, quality, and accessibility of atomistic data. In turn, there are opportunities for a new generation of generally applicable datasets and distillable models.

<br>




<br>

### **Coarse-grained versus fully atomistic machine learning for zeolitic imidazolate frameworks**

_Z. Faure Beaulieu, T. Nicholas, <u>J. Gardner</u>, A. Goodwin and V. Deringer_ \
Chemical Communications 2023

🔖[Paper](https://pubs.rsc.org/en/content/articlelanding/2023/CC/d3cc02265j) --- 📝[Pre-print](https://arxiv.org/abs/2305.05536) --- 🤖[Code](https://github.com/ZoeFaureBeaulieu/cg-gprs) --- 💿[Data](https://github.com/tcnicholas/hZIF-data)

<img align="right" width="300" style="padding: 0 20px" src="/cg-ZIFs.png">

Zeolitic imidazolate frameworks are widely thought of as being analogous to inorganic AB₂ phases. We test the validity of this assumption by comparing simplified and fully atomistic machine-learning models for local environments in ZIFs. Our work addresses the central question to what extent chemical information can be "coarse-grained" in hybrid framework materials.

<br>


### **How to validate machine-learned interatomic potentials**

_J. Morrow, <u>J. Gardner</u> and V. Deringer_ \
Journal of Chemical Physics 2023

🔖[Paper](https://doi.org/10.1063/5.0139611) --- 📝[Pre-print](https://arxiv.org/abs/2211.12484) --- 🤖[Code](https://github.com/MorrowChem/how-to-validate-potentials)

<img align="right" width="500" style="padding: 0 20px" src="/scaling-plot.png">

Machine learning (ML) approaches enable large-scale atomistic simulations with near-quantum-mechanical accuracy. With the growing availability of these methods there arises a need for careful validation, particularly for physically agnostic models - that is, for potentials which extract the nature of atomic interactions from reference data. Here, we review the basic principles behind ML potentials and their validation for atomic-scale materials modeling. We discuss best practice in defining error metrics based on numerical performance as well as physically guided validation. We give specific recommendations that we hope will be useful for the wider community, including those researchers who intend to use ML potentials for materials "off the shelf".

<br>


### **Using spectroscopy to probe relaxation, decoherence, and localization of photoexcited states in π-conjugated polymers**

_W. Barford, <u>J. Gardner</u>, and J. R. Mannouch_ \
Faraday Discussions 2020


🔖[Paper](https://pubs.rsc.org/en/content/articlehtml/2020/fd/c9fd00054b) --- 📋[PDF](https://ora.ox.ac.uk/objects/uuid:c0fbda1b-cd53-481a-87ec-5d3d7a76efb7/download_file?safe_filename=barford.pdf&file_format=application%2Fpdf&type_of_work=Conference+item)

<img align="right" height="200" style="padding: 0 20px" src="/2d-spect.gif">

We use the coarse-grained Frenkel-Holstein model to simulate the relaxation, decoherence, and localization of photoexcited states in conformationally disordered π-conjugated polymers. The dynamics are computed via wave-packet propagation using matrix product states and the time evolution block decimation method. The ultrafast (i.e., t < 10 fs) coupling of an exciton to C–C bond vibrations creates an exciton–polaron. The relatively short (ca. 10 monomers) exciton-phonon correlation length causes ultrafast exciton-site decoherence, which is observable on conformationally disordered chains as fluorescence depolarization. Dissipative coupling to the environment (modelled via quantum jumps) causes the localization of quasi-extended exciton states (QEESs) onto local exciton ground states (LEGSs, i.e., chromophores). This is observable as lifetime broadening of the 0–0 transition (and vibronic satellites) of the QEES in two-dimensional electronic coherence spectroscopy. However, as this process is incoherent, neither population increases of the LEGSs nor coherences with LEGSs are observable.

## 🎤 Talks and Posters

-   [Talk and slides](https://drive.google.com/file/d/1P_0Fg4Hv7McC53b0MVGtum3IyOH1bMzB/view?usp=sharing) presented at the [LJC MLIP workshop, Cambridge, 2025](https://ljc.group.cam.ac.uk/mlip-2025)
-   [Poster](https://github.com/jla-gardner/jla-gardner/blob/main/NeurIPs-Cambridge-Poster.pdf) presented at the 2023 [NeurIPs @ Cambridge meetup](https://www.neuripsmeetupcambridge.info)
-   [Talk and slides](https://drive.google.com/file/d/1VpN9N34vtPBvZ8NEbebjM02adPwKUtaH/view?usp=sharing) presented at the 2023 [SIMPLAIX Workshop](https://simplaix-workshop2023.h-its.org) for "Machine Learning for Multiscale Molecular Modeling".
-   [Poster]() presented at the 2023 [CECAM PsiK Research Conference](https://sites.google.com/view/cecam-psik-2023/home).

## 🎓 Other Works

-   **Applying Two Dimensional Spectroscopy to Study the Dynamics of Photo-excited States in $\pi$-Conjugated Polymers** - My MChem Masters Thesis - [Link](https://github.com/jla-gardner/jla-gardner/blob/main/MChem-Thesis.pdf)

-   **Using Neural Network Interpretability Methods to Understand Knowledge Distillation** - My MSc Thesis - [Link](https://github.com/jla-gardner/jla-gardner/blob/main/MSc-Thesis.pdf)