# Power BI Dashboard Build Guide

> **Current Status:** Power BI Desktop is not yet installed on this machine, so **`PowerBi/dashboard.pbix` is currently pending**.  
> Follow the steps below once Power BI Desktop is installed to build the interactive dashboard from [`Data/cleaned_student_data.csv`](../Data/cleaned_student_data.csv).

---

## 1. Connect & Prepare the Dataset

1. Open **Power BI Desktop**.
2. Click **Home → Get Data → Text/CSV** and select `Data/cleaned_student_data.csv`.
3. Click **Transform Data** to open **Power Query Editor**.
4. Verify column data types in `cleaned_student_data`:
   - `Student_ID`, `Name`, `Section`, `Grade`, `Result`, `Attendance_Status`, `Needs_Support`, `Data_Quality_Flag`: **Text**
   - `Python`, `DBMS`, `DSA`, `Classes_Attended`, `Total_Classes`, `Total_Marks`, `Rank`: **Whole Number**
   - `Attendance_Percentage`, `Average_Marks`: **Decimal Number**

### Enable the Subject Slicer & Subject-Wise Visual (Unpivot Pattern)
Because `Python`, `DBMS`, and `DSA` are separate columns in `cleaned_student_data`, creating a normalized helper table lets you filter by **Subject** without double-counting student KPIs:

1. In Power Query Editor, right-click `cleaned_student_data` → **Duplicate** and rename the copy to `Subject_Marks`.
2. In `Subject_Marks`, keep only: `Student_ID`, `Python`, `DBMS`, `DSA` (select those columns → **Remove Other Columns**).
3. Select `Python`, `DBMS`, `DSA` → go to **Transform → Unpivot Columns**.
4. Rename `Attribute` to `Subject` and `Value` to `Subject_Marks` (type: **Whole Number**).
5. Click **Home → Close & Apply**.
6. Go to **Model View** and confirm a **Many-to-One (`*:1`)** relationship between `Subject_Marks[Student_ID]` and `cleaned_student_data[Student_ID]` (Cross-filter direction: **Single** or **Both** if you want the Subject slicer to filter student visuals).

*(Optional Calculated Column in `cleaned_student_data` for Attendance Distribution chart)*:
```dax
Attendance Band =
SWITCH(
    TRUE(),
    'cleaned_student_data'[Attendance_Percentage] >= 90, "Excellent (>= 90%)",
    'cleaned_student_data'[Attendance_Percentage] >= 75, "Satisfactory (75% - 89%)",
    "Low (< 75%)"
)
```

---

## 2. Create DAX Measures

Create a new measure table (or add directly to `cleaned_student_data` via **Modeling → New Measure**):

```dax
Total Students = COUNTROWS('cleaned_student_data')
```

```dax
Average Marks = ROUND(AVERAGE('cleaned_student_data'[Average_Marks]), 2)
```

```dax
Average Attendance (%) = ROUND(AVERAGE('cleaned_student_data'[Attendance_Percentage]), 2)
```

```dax
Pass Percentage =
DIVIDE(
    CALCULATE(
        COUNTROWS('cleaned_student_data'),
        'cleaned_student_data'[Result] = "Pass"
    ),
    [Total Students],
    0
)
```
*(Format `Pass Percentage` as **Percentage** with 2 decimal places.)*

```dax
Students Requiring Attention =
COALESCE(
    CALCULATE(
        COUNTROWS('cleaned_student_data'),
        'cleaned_student_data'[Needs_Support] = "Yes"
    ),
    0
)
```

```dax
Subject Avg Marks = ROUND(AVERAGE('Subject_Marks'[Subject_Marks]), 2)
```

---

## 3. Recommended Page Layout (16:9 Canvas)

Design a single clean overview page (`Student Performance & Attendance`) structured into 4 horizontal bands:

1. **Top Header & Slicers**
   - Title text box: **Student Performance & Attendance Dashboard**
   - Three horizontal dropdown/tile slicers:
     - **Section** (`'cleaned_student_data'[Section]`)
     - **Subject** (`'Subject_Marks'[Subject]`)
     - **Grade** (`'cleaned_student_data'[Grade]`)

2. **KPI Card Row (5 Cards across the top)**
   - **Total Students** (`[Total Students]` — expected `10`)
   - **Average Marks** (`[Average Marks]` — expected `79.27`)
   - **Average Attendance (%)** (`[Average Attendance (%)]` — expected `87.89`)
   - **Pass Percentage** (`[Pass Percentage]` — expected `100.00%`)
   - **Students Requiring Attention** (`[Students Requiring Attention]` — expected `1`)

3. **Core Analysis Row (3 Charts)**
   - **Subject-wise Average Marks** (*Clustered Column Chart*):
     - X-axis: `Subject_Marks[Subject]`
     - Y-axis: `[Subject Avg Marks]`
     - Turn **Data labels** ON.
   - **Student Performance Comparison** (*Clustered Bar Chart*):
     - Y-axis: `cleaned_student_data[Name]` (sort descending by `Average Marks`)
     - X-axis: `[Average Marks]`
     - Apply conditional bar color: `#C73E1D` when `Needs_Support = "Yes"`, else `#1F4E79`.
   - **Grade Distribution** (*Donut Chart* or *Clustered Column Chart*):
     - Legend / X-axis: `cleaned_student_data[Grade]`
     - Values: `[Total Students]`

4. **Attendance & Actionable Tables Row**
   - **Attendance vs. Marks Relationship** (*Scatter Chart*):
     - X-axis: `cleaned_student_data[Attendance_Percentage]`
     - Y-axis: `cleaned_student_data[Average_Marks]`
     - Values / Details: `cleaned_student_data[Name]`
     - Legend: `cleaned_student_data[Section]`
     - Add an **X-axis Constant Line** at `75` (dashed red) to mark the 75% attendance requirement.
   - **Attendance Distribution** (*Clustered Column Chart*):
     - X-axis: `cleaned_student_data[Attendance Band]`
     - Y-axis: `[Total Students]`
   - **Top Performers & Low Attendance Tables** (*Two compact Table visuals*):
     - **Top-Performing Students**: Columns `Rank`, `Name`, `Section`, `Total_Marks`, `Average_Marks`, `Grade`. Apply Visual-level filter: `Rank <= 3` (or Top N = 3 by `Total_Marks`).
     - **Students Requiring Attention / Low Attendance**: Columns `Student_ID`, `Name`, `Section`, `Attendance_Percentage`, `Average_Marks`, `Needs_Support`. Apply Visual-level filter: `Needs_Support = "Yes"` (or `Attendance_Percentage < 75`).

---

## 4. Theme, Colors & Typography

Keep the styling consistent with the Python charts in `Reports/charts/`:

- **Canvas Background:** `#F8FAFC` (soft off-white)
- **Card / Visual Background:** `#FFFFFF` with subtle light-gray border (`#E2E8F0`) and `8px` rounded corners
- **Primary Color:** `#1F4E79` (Deep Navy)
- **Secondary Accent:** `#2E86AB` (Teal Blue)
- **Alert / Low Attendance:** `#C73E1D` (Muted Red)
- **Positive / Pass Accent:** `#2E7D32` (Green)
- **Font Family:** `Segoe UI` (Titles `13pt–14pt Bold`, KPI callout values `24pt–28pt Bold`, Axis/Labels `10pt`)

---

## 5. Save & Export Screenshots

1. Save the finished file as `PowerBi/dashboard.pbix`.
2. Capture clear screenshots of the full dashboard (and any slicer interactions) and save them inside `Screenshots/` (for example, `Screenshots/dashboard_overview.png`) so they can be embedded in `README.md`.
