---
title: "John Gardner"
---

<img align="right" height="200" style="border-radius: 50%; padding: 20px" src="imgs/me.png">

# John Gardner

I'm a DPhil student in the Department of Inorganic Chemistry at the University of Oxford.
My research is supervised by [Prof. Volker Deringer](https://www.chem.ox.ac.uk/people/volker-deringer) and funded by an [EPA Cephalosporin Scholarship](https://www.linacre.ox.ac.uk/scholarships/epa-cephalosporin-scholarship), an EPSRC DTP award and directly by the [Department of Chemistry, University of Oxford](https://www.chem.ox.ac.uk).

I am broadly interested in _(modern)_ Machine Learning and its application to materials science.
My recent research interests include the investigation of synthetic data labels as a general pretraining task for atomistic deep learning, and the development of more rigorous testing frameworks for the validation of machine-learned interatomic potentials.
Previously, I have also worked on interpretability methodology for computer vision models, and on the computational simulation of photo-dynamics in organic semiconductors.

Before starting my PhD, I ranked 4th in my year at the University of Oxford, where I studied for an MChem in Chemistry. During the summer of my 3rd year, I worked as an intern at [TPP](https://tpp-uk.com), developing NLP-based ML models to perform accelerated disease diagnosis.
After my undergrad, I then worked for 2 years as part of an [ML research group](https://ocadogroup.com/technology/research-lab/) in industry, where my time was predominantly spent working with CV models for autonomous navigation and Monte-Carlo tree search for warehouse optimization. Simultaneously, I also completed an MSc in Computer Science and Data Analytics at the University of York, achieving a Distinction.

<div style="text-align: center">

<a href="https://github.com/jla-gardner">
    <img height="40px" style="margin: 0 5px" src="imgs/github-mark.svg">
</a>
<a href="https://scholar.google.com/citations?user=797Gg3sAAAAJ&hl=en">
    <img height="40px" style="margin: 0 5px" src="imgs/google-scholar.png">
</a>
<a href="https://twitter.com/jla_gardner">
    <img height="40px" style="margin: 0 5px" src="imgs/twitter.svg">
</a>
<a href="https://www.linkedin.com/in/jla-gardner/">
    <img height="40px" style="margin: 0 5px" src="imgs/linkedin.png">
</a>
<a href="https://orcid.org/0009-0006-7377-7146">
    <img height="40px" style="margin: 0 5px" src="imgs/orcid.png">
</a>

</div>

## 📖 Publications

<img align="right" width="400" style="padding: 0 20px" src="imgs/nnp-pre-train-source.svg">

### **Synthetic pre-training for neural-network interatomic potentials**

_<u>John L.A. Gardner</u>, Kathryn T. Baker and Volker L. Deringer_

🔖[Paper](https://iopscience.iop.org/article/10.1088/2632-2153/ad1626) --- 📝[Pre-print](https://arxiv.org/abs/2307.15714) --- 🤖[Code](https://github.com/jla-gardner/nnp-pre-training/tree/master)

Machine learning (ML) based interatomic potentials have transformed the field of atomistic materials modelling. However, ML potentials depend critically on the quality and quantity of quantum-mechanical reference data with which they are trained, and therefore develop- ing datasets and training pipelines is becoming an increasingly central challenge. Leveraging the idea of “synthetic” (artificial) data that is common in other areas of ML research, we here show that synthetic atomistic data, themselves obtained at scale with an existing ML po- tential, constitute a useful pre-training task for neural-network interatomic potential models. Once pre-trained with a large synthetic dataset, these models can be fine-tuned on a much smaller, quantum-mechanical one, improving numerical accuracy and stability in computa- tional practice. We demonstrate feasibility for a series of equivariant graph-neural-network potentials for carbon, and we carry out initial experiments to test the limits of the approach.

<img align="right" width="400" style="padding: 0 20px" src="imgs/synth-data-paper.svg">

### **Synthetic data enable experiments in atomistic machine learning**

_<u>John L.A. Gardner</u>, Zoé Faure Beaulieu and Volker L. Deringer_

🔖[Paper](https://pubs.rsc.org/en/content/articlelanding/2023/dd/d2dd00137c) --- 📝[Pre-print](https://arxiv.org/abs/2211.16443) --- 🤖[Code](https://github.com/jla-gardner/synthetic-fine-tuning-experiments) --- 💿[Data](https://github.com/jla-gardner/carbon-data)

Machine-learning models are increasingly used to predict properties of atoms in chemical systems. There have been major advances in developing descriptors and regression frameworks for this task, typically starting from (relatively) small sets of quantum-mechanical reference data. Larger datasets of this kind are becoming available, but remain expensive to generate. Here we demonstrate the use of a large dataset that we have “synthetically” labelled with per-atom energies from an existing ML potential model. The cheapness of this process, compared to the quantum-mechanical ground truth, allows us to generate millions of datapoints, in turn enabling rapid experimentation with atomistic ML models from the small- to the large-data regime. This approach allows us here to compare regression frameworks in depth, and to explore visualisation based on learned representations. We also show that learning synthetic data labels can be a useful pre-training task for subsequent fine-tuning on small datasets. In the future, we expect that our open-sourced dataset, and similar ones, will be useful in rapidly exploring deep-learning models in the limit of abundant chemical data.

<img align="right" width="400" style="padding: 0 20px" src="imgs/cg-ZIFs.png">

### **Coarse-grained versus fully atomistic machine learning for zeolitic imidazolate frameworks**

_Zoé Faure Beaulieu, Thomas C. Nicholas, <u>John L. A. Gardner</u>, Andrew L. Goodwin, Volker L. Deringer_

🔖[Paper](https://pubs.rsc.org/en/content/articlelanding/2023/CC/d3cc02265j) --- 📝[Pre-print](https://arxiv.org/abs/2305.05536) --- 🤖[Code](https://github.com/ZoeFaureBeaulieu/cg-gprs) --- 💿[Data](https://github.com/tcnicholas/hZIF-data)

Zeolitic imidazolate frameworks are widely thought of as being analogous to inorganic AB₂ phases. We test the validity of this assumption by comparing simplified and fully atomistic machine-learning models for local environments in ZIFs. Our work addresses the central question to what extent chemical information can be "coarse-grained" in hybrid framework materials.

<img align="right" width="400" style="padding: 0 20px" src="imgs/scaling-plot.png">

### **How to validate machine-learned interatomic potentials**

_Joe. D. Morrow, <u>John L.A. Gardner</u> and Volker L. Deringer_

🔖[Paper](https://doi.org/10.1063/5.0139611) --- 📝[Pre-print](https://arxiv.org/abs/2211.12484) --- 🤖[Code](https://github.com/MorrowChem/how-to-validate-potentials)

Machine learning (ML) approaches enable large-scale atomistic simulations with near-quantum-mechanical accuracy. With the growing availability of these methods there arises a need for careful validation, particularly for physically agnostic models - that is, for potentials which extract the nature of atomic interactions from reference data. Here, we review the basic principles behind ML potentials and their validation for atomic-scale materials modeling. We discuss best practice in defining error metrics based on numerical performance as well as physically guided validation. We give specific recommendations that we hope will be useful for the wider community, including those researchers who intend to use ML potentials for materials "off the shelf".

<img align="right" height="200" style="padding: 0 20px" src="imgs/2d-spect.gif">

### **Using spectroscopy to probe relaxation, decoherence, and localization of photoexcited states in π-conjugated polymers**

_William Barford, <u>John L.A. Gardner</u>, and Jonathan R. Mannouch_

🔖[Paper](https://pubs.rsc.org/en/content/articlehtml/2020/fd/c9fd00054b) --- 📋[PDF](https://ora.ox.ac.uk/objects/uuid:c0fbda1b-cd53-481a-87ec-5d3d7a76efb7/download_file?safe_filename=barford.pdf&file_format=application%2Fpdf&type_of_work=Conference+item)

We use the coarse-grained Frenkel–Holstein model to simulate the relaxation, decoherence, and localization of photoexcited states in conformationally disordered π-conjugated polymers. The dynamics are computed via wave-packet propagation using matrix product states and the time evolution block decimation method. The ultrafast (i.e., t < 10 fs) coupling of an exciton to C–C bond vibrations creates an exciton–polaron. The relatively short (ca. 10 monomers) exciton-phonon correlation length causes ultrafast exciton-site decoherence, which is observable on conformationally disordered chains as fluorescence depolarization. Dissipative coupling to the environment (modelled via quantum jumps) causes the localization of quasi-extended exciton states (QEESs) onto local exciton ground states (LEGSs, i.e., chromophores). This is observable as lifetime broadening of the 0–0 transition (and vibronic satellites) of the QEES in two-dimensional electronic coherence spectroscopy. However, as this process is incoherent, neither population increases of the LEGSs nor coherences with LEGSs are observable.

## Presentations

### _Synthetic Data for Atomistic Machine Learning_

-   [Talk and slides](https://drive.google.com/file/d/1VpN9N34vtPBvZ8NEbebjM02adPwKUtaH/view?usp=sharing) presented at the 2023 [SIMPLAIX Workshop](https://simplaix-workshop2023.h-its.org) for "Machine Learning for Multiscale Molecular Modeling".
-   [Poster]() presented at the 2023 [CECAM PsiK Research Conference](https://sites.google.com/view/cecam-psik-2023/home).
-   [Poster](https://github.com/jla-gardner/jla-gardner/blob/main/NeurIPs-Cambridge-Poster.pdf) presented at the 2023 [NeurIPs @ Cambridge meetup](https://www.neuripsmeetupcambridge.info)

## Other Works

-   **Applying Two Dimensional Spectroscopy to Study the Dynamics of Photo-excited States in $\pi$-Conjugated Polymers** - My MChem Masters Thesis - [Link](https://github.com/jla-gardner/jla-gardner/blob/main/MChem-Thesis.pdf)

-   **Using Neural Network Interpretability Methods to Understand Knowledge Distillation** - My MSc Thesis - [Link](https://github.com/jla-gardner/jla-gardner/blob/main/MSc-Thesis.pdf)

## 🤖 Code #OpenScience

I am a keen proponent of open science, and so I ensure that all of my code is available on GitHub. I am also a strong believer in the importance of reproducibility, and I try to make all of my code as easy to use as possible.

Among other projects, I have developed the following packages:

<img align="right" width="200" style="padding: 0 20px" src="https://raw.githubusercontent.com/jla-gardner/load-atoms/main/dev/docs/source/logo.svg">

### Load Atoms

"A package for loading atomistic databases. (Large Open Access Datasets for ATOmistic Materials Science)."
[Website](https://jla-gardner.github.io/load-atoms/).

### Locache

"A single-file utility library for caching the results of deterministic and pure function calls to disk, exposed via the @persist decorator.
These caches are persistent across runs of the program. If changes to the function's source code are detected, the cache is reset. This can also be manually performed with the reset function."
[Website](https://github.com/jla-gardner/locache).

### Digital Experiments

"A lightweight python library for keeping track of, and optimizing, configuration and results for digital experiments." [Website](https://github.com/jla-gardner/digital-experiments).

<a href="https://jla-gardner.github.io/load-atoms/">
<img width="48%" style="margin: 3px 0.5%" src="https://github-readme-stats.vercel.app/api/pin/?username=jla-gardner&repo=load-atoms&show_owner=true&theme=transparent">
</a>
<a href="https://github.com/jla-gardner/locache">
<img width="48%" style="margin: 3px 0.5%" src="https://github-readme-stats.vercel.app/api/pin/?username=jla-gardner&repo=locache&show_owner=true&theme=transparent">
</a>
<a href="https://github.com/jla-gardner/digital-experiments">
<img width="48%" style="margin: 3px 0.5%" src="https://github-readme-stats.vercel.app/api/pin/?username=jla-gardner&repo=digital-experiments&show_owner=true&theme=transparent">
</a>
