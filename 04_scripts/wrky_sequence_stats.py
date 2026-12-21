from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import pandas as pd

def analyze_wrky_sequences(fasta_path, output_csv):
    records_data = []
    for record in SeqIO.parse(fasta_path, "fasta"):
        if not record.id.startswith("PnWRKY"):
            continue
        seq_str = str(record.seq).replace("*", "").replace("X", "")
        analysis = ProteinAnalysis(seq_str)
        records_data.append({
            "Gene_ID": record.id,
            "Length_aa": len(seq_str),
            "Molecular_Weight_kDa": round(analysis.molecular_weight() / 1000, 2),
            "Isoelectric_Point_pI": round(analysis.isoelectric_point(), 2),
            "GRAVY": round(analysis.gravy(), 3),
            "Instability_Index": round(analysis.instability_index(), 2)
        })
    df = pd.DataFrame(records_data)
    df.to_csv(output_csv, index=False)
    print(f"Processed {len(df)} PnWRKY sequences -> {output_csv}")

if __name__ == "__main__":
    analyze_wrky_sequences("../01_sequences/PnWRKY_138_and_homologs.fasta", "PnWRKY_physicochemical_properties.csv")