# Genome-Wide Identification and Characterization of WRKY Transcription Factors in *Piper nigrum*

## 📌 Project Overview
This repository presents a computational genomics workflow for the genome-wide identification, phylogenetic classification, conserved motif profiling, and exon-intron structural characterization of the **WRKY transcription factor family** in black pepper (*Piper nigrum*). 

---

## 📊 Key Findings & Summary Metrics
* **Genome & Gene Prediction:** Analysis of the *Piper nigrum* assembly (containing **61.36%** repetitive elements, including 29.38% LTR elements and 11.44% DNA transposons) yielded **54,420 predicted protein-coding genes** via AUGUSTUS.
* **WRKY Gene Identification:** After HMMER profiling (`PF03106`), CD-HIT redundancy filtering, and SMART domain validation, a total of **138 non-redundant *PnWRKY* genes** were identified.
* **Phylogenetic Classification:** Maximum Likelihood phylogenetic reconstruction (MAFFT + RAxML) using **138 *PnWRKY* sequences** and **22 plant homologs** grouped the family into **4 major evolutionary clusters (Groups I–IV)**.
* **Zinc Finger & Domain Architecture:**
  * **Group I:** Characterized by double WRKY domains and **Cys₂His₂** zinc finger motifs (20 members in Group I, 6 in Group II, 4 in Group IV).
  * **Group III:** Lacks the standard Cys₂His₂ motif and uniquely contains **2 Cys₂HisCys** zinc finger motifs.
  * **Group IV:** Enriched with **Cys₂Cys₂** zinc finger motifs (8 members), alongside 1 in Group I, 4 in Group II, and 2 in Group III.
* **Gene Structure (GSDS):** Exon-intron mapping revealed conserved structural organization with exon counts ranging from **3 to 5 exons** per gene.

---

## 🛠️ Bioinformatics Pipeline & Tools Used

| Analysis Stage | Tools & Databases | Purpose |
| :--- | :--- | :--- |
| **Gene Prediction & Filtering** | AUGUSTUS, CD-HIT | Ab initio gene prediction and removal of redundant isoforms |
| **Domain Identification** | HMMER (`hmmsearch`), Pfam (`PF03106`), SMART | Identification and verification of conserved WRKY and zinc-finger domains |
| **Sequence Alignment** | MAFFT | Multiple sequence alignment of 160 WRKY protein sequences |
| **Phylogenetic Analysis** | RAxML | Maximum Likelihood tree construction with bootstrap support |
| **Gene Structure & Visuals** | GSDS 2.0 (Gene Structure Display Server) | Exon-intron organization and UTR mapping |
| **Data Processing** | Python (`Biopython`, `Pandas`) | Sequence parsing and physicochemical property profiling |

---

## 📂 Repository Structure
* `01_sequences/` — Curated *PnWRKY* FASTA sequences and CD-HIT clustering outputs.
* `02_domain_and_hmm_analysis/` — WRKY HMM profile, HMMER search outputs, genome assembly stats, and SMART domain architectures.
* `03_phylogeny_and_structure/` — MAFFT alignment, RAxML Newick partitions, phylogenetic tree figure, comparative WRKY gene distribution across plant species, and GSDS exon-intron diagrams.
* `04_scripts/` — Python script for automated sequence statistics and physicochemical calculation.


---
*© 2026 Alen Johnson. All rights reserved. Shared strictly for portfolio and recruitment demonstration.*
