import pandas as pd
import os

def clean_company_name(name):
    if not isinstance(name, str):
        return "your team"
    # Remove common suffixes and descriptors for a "Hi [Name]" feel
    clean = name.split('|')[0].split('-')[0].strip()
    # Remove common words
    for suffix in ["Group", "Real Estate", "Realtors", "Agency", "Property"]:
        clean = clean.replace(suffix, "").strip()
    return clean if clean else "there"

def generate_pitches():
    input_file = 'leads_temp.xlsx'
    output_path = r'C:\Users\eyesi\.gemini\antigravity\brain\a93971d2-0daf-4ff3-8610-a6b905bf7898\personalized_pitches.md'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    df = pd.read_excel(input_file)
    
    template = """
### Lead #{idx}: {full_name} ({phone})
---
**[FREE IF NOT WOW’D]**

Hi {short_name}, I came across {full_name} and noticed you have a great presence. I’m Swarnim, and I specialize in scaling property groups through **AI systems**, **premium web development**, and high-performance **lead generation**.

Most sites are just 'static flyers'—I build high-end web experiences with cinematic animations that keep leads engaged longer, combined with **AI Predictive Models** (like the ones I built for Ames Housing Market) to help you identify market Alpha before your competitors do.

I’m so confident in the 'wow' factor and the data-driven ROI I bring that **the service is completely free if you’re not 100% satisfied with the final output.**

Would you be open to a 2-minute walkthrough of how I can turn your digital presence into a scaling machine?

Best, Swarnim

---
"""

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# 🚀 Personalized Outreach Pitches\n\n")
        f.write("Total Leads: {}\n\n".format(len(df)))
        
        for i, row in df.iterrows():
            full_name = str(row.get('Name', 'Unknown Company'))
            phone = str(row.get('Phone', 'No Phone'))
            short_name = clean_company_name(full_name)
            
            pitch = template.format(
                idx=i+1,
                full_name=full_name,
                phone=phone,
                short_name=short_name
            )
            f.write(pitch)
            
    print(f"Successfully generated {len(df)} pitches to {output_path}")

if __name__ == "__main__":
    generate_pitches()
