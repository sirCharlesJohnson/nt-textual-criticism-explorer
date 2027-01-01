# 📜 Historical Jesus & New Testament Textual Criticism Explorer

An interactive Streamlit study tool and data explorer for examining early Greek New Testament manuscripts, major textual variants, academic lectures, non-Christian historical witnesses, and Synoptic Gospel parallels.

🔗 **Live App:** [Launch NT Textual Criticism Explorer](https://nt-textual-criticism-explorer-muckmhkkwfdhamouv8yqlb.streamlit.app)

---

## ✨ Features

* **1. Early New Testament Manuscript Explorer**
  * Filter key papyri (P52, P46, P66, P75, P45, P72), great uncials (*Sinaiticus*, *Vaticanus*, *Alexandrinus*, *Bezae*, *Ephraemi*, *Claromontanus*, *Washingtonianus*), and minuscules (*33*, *1739*) by category and text-type.
  * Explore KPI metrics, century distribution bar charts, text-type breakdown visuals, and an **interactive world provenance map** showing where each manuscript is housed today.
* **2. Textual Variant & Passage Comparator**
  * Compare earliest manuscript readings side-by-side against later Byzantine/majority readings across major variants (*Mark 16:9–20*, *John 7:53–8:11*, *1 John 5:7–8*, *John 1:18*, *Luke 22:43–44*, *Mark 1:41*, *Luke 11:2–4*, *Matthew 19:9*).
  * Includes scholarly consensus notes and D.C. Parker's *The Living Text of the Gospels* case studies.
* **3. Historical Jesus & Academic Lecture Hub**
  * Watch curated university lectures and interviews from scholars including **Dale B. Martin**, **D.C. Parker**, **Daniel B. Wallace**, **Bart D. Ehrman**, **N.T. Wright**, and **Paula Fredriksen**.
* **4. Non-Christian Historical Sources**
  * Review primary text excerpts and historical significance from **Flavius Josephus**, **Cornelius Tacitus**, **Pliny the Younger**, **Suetonius**, and **Mara bar Serapion**.
* **5. Synoptic Gospels & Q-Source Comparator**
  * Compare 10 parallel pericopes across **Matthew, Mark, and Luke** side-by-side in a 3-column layout to examine Markan priority, Q-source material, and editorial redaction.

---

## 📸 Screenshots

* **Manuscript Explorer & World Map:**
  ![Manuscript Explorer](assets/manuscript_explorer.png)

* **Textual Variant Comparator:**
  ![Variant Comparator](assets/variant_comparator.png)

* **Academic Lecture Hub:**
  ![Lecture Hub](assets/lecture_hub.png)

---

## 🛠️ Tech Stack & Local Setup

* **Frontend & Hosting:** Streamlit & Streamlit Community Cloud
* **Data & Visualization:** Python, Pandas, Plotly Express (Bar, Donut, & Geo Scatter Maps)

To run locally:
```bash
git clone https://github.com/sirCharlesJohnson/nt-textual-criticism-explorer.git/sirCharlesJohnson/
cd nt-textual-criticism-explorer
pip install -r requirements.txt
streamlit run nt_explorer.py
```
