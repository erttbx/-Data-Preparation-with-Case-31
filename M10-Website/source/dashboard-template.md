---
title: "Case 31 | Member Insights"
author: "Yujia Luo"
format:
  dashboard:
    orientation: rows
    scrolling: true
    theme: [cosmo, theme.scss]
    css: styles.css
jupyter: python3
execute:
  echo: false
  warning: false
---

```{python}
#| label: setup
#| include: false
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

df = pd.read_csv('data/case31.csv')
services = {
 'q13':'Regular share accounts', 'q14':'Special subaccounts',
 'q15':'Christmas club accounts', 'q16':'Individual retirement accounts',
 'q17':'MasterCard credit cards', 'q18':'Signature loans',
 'q19':'New car loans', 'q20':'Late model car loans',
 'q21':'Older model car loans', 'q22':'Household/appliance loans',
 'q23':'Recreational loans', 'q24':'Share collateralized loans',
 'q25':'IRA loans', 'q26':'Line of credit loans'
}
items = {'q3':'Courteous','q4':'Helpful','q5':'Professional','q6':'Available'}
# Use the original q fields; the *_r fields in the CSV have other recodes.
aw = pd.DataFrame([
 {'Question':q,'Service':label,'Valid n':int(df[q].isin([1,2,3]).sum()),
  'Used':(df.loc[df[q].isin([1,2,3]),q]==1).mean()*100,
  'Aware, unused':(df.loc[df[q].isin([1,2,3]),q]==2).mean()*100,
  'Unaware':(df.loc[df[q].isin([1,2,3]),q]==3).mean()*100}
 for q,label in services.items()
])
emp = pd.DataFrame([
 {'Question':q,'Attribute':label,'Valid n':int(df[q].isin([1,2,3,4,5]).sum()),
  'Agree / strongly agree (%)':(df.loc[df[q].isin([1,2,3,4,5]),q]>=4).mean()*100}
 for q,label in items.items()
])
plt.rcParams.update({'font.size':11,'axes.spines.top':False,
 'axes.spines.right':False,'axes.spines.left':False,
 'axes.labelcolor':'#385464','text.color':'#182e3c',
 'axes.titleweight':'bold','figure.facecolor':'white'})
top = aw.sort_values('Unaware',ascending=False).iloc[0]
```

# Overview

## Row

```{python}
#| content: valuebox
#| title: Records in the supplied file
#| icon: people
#| color: primary
{'value': str(len(df))}
```

```{python}
#| content: valuebox
#| title: Courteous employees — agree / strongly agree
#| icon: chat-heart
#| color: primary
{'value': f"{emp.iloc[0]['Agree / strongly agree (%)']:.1f}%"}
```

```{python}
#| content: valuebox
#| title: Largest service awareness gap
#| icon: megaphone
#| color: secondary
{'value': f"{top['Unaware']:.1f}%", 'subtitle': top['Service']}
```

## Row

### Service awareness gaps

```{python}
#| label: fig-awareness
#| fig-alt: "Horizontal bars showing the five services with the largest unaware percentages."
#| fig-width: 8
#| fig-height: 4.5
ranked = aw.nlargest(5,'Unaware').sort_values('Unaware')
fig,ax = plt.subplots(figsize=(8,4.5))
ax.barh(ranked['Service'],ranked['Unaware'],color='#146b72',height=.6)
for i,(_,r) in enumerate(ranked.iterrows()):
 ax.text(r['Unaware']+1,i,f"{r['Unaware']:.1f}%",va='center')
ax.set_xlim(0,85)
ax.set_xlabel('Unaware of the service (% of valid item responses)')
ax.tick_params(axis='y',length=0)
fig.tight_layout()
plt.show()
```

### Employee service ratings

```{python}
#| label: fig-employee
#| fig-alt: "Bars showing agreement with courteous, helpful, professional, and available employee statements."
#| fig-width: 7
#| fig-height: 4.5
fig,ax = plt.subplots(figsize=(7,4.5))
ax.bar(emp['Attribute'],emp['Agree / strongly agree (%)'],color=['#146b72','#277d84','#53959c','#8bb7bc'])
for i,v in enumerate(emp['Agree / strongly agree (%)']):
 ax.text(i,v+2,f'{v:.1f}%',ha='center')
ax.set_ylim(0,105)
ax.set_ylabel('Agree or strongly agree (%)')
ax.set_xlabel('Employee attribute; valid n = 128 per item')
fig.tight_layout()
plt.show()
```

## Row

### Decision notes

```{python}
display(Markdown(f"""
**Audience:** a credit union marketing or member-services manager.

**Communication priority:** {top['Service']} has the largest observed unaware share ({top['Unaware']:.1f}%). Verify the item coding and product relevance before selecting a communication campaign.

**Service priority:** availability receives the lowest agreement among these four employee items ({emp.iloc[3]['Agree / strongly agree (%)']:.1f}%). A follow-up study could examine hours, channels, or wait times; these data alone do not identify the cause.

**Next step:** combine awareness findings with product eligibility, demand, and borrowing data before making an investment decision. High unawareness does not establish unmet demand.

[Home](index.html) · [Listings](listings.html) · [Source and methods](#methods)
"""))
```

# Detail

## Row

### Awareness and use across services

```{python}
#| label: fig-service-detail
#| fig-alt: "Stacked bars for each service split into used, aware but unused, and unaware. Each bar totals 100 percent."
#| fig-width: 12
#| fig-height: 7
ordered = aw.sort_values('Unaware')
fig,ax = plt.subplots(figsize=(12,7))
left=np.zeros(len(ordered))
for col,color in [('Used','#146b72'),('Aware, unused','#80b3b9'),('Unaware','#d7e3eb')]:
 ax.barh(ordered['Service'],ordered[col],left=left,label=col,color=color)
 left+=ordered[col].to_numpy()
ax.set_xlim(0,100)
ax.set_xlabel('Percentage of valid responses to each service item')
ax.legend(loc='upper center',bbox_to_anchor=(.5,1.12),ncol=3,frameon=False)
ax.tick_params(axis='y',length=0)
fig.tight_layout()
plt.show()
```

## Row

### Headquarters-area comparison

```{python}
#| label: fig-location
#| fig-alt: "Grouped bars comparing employee agreement percentages for members inside and outside the headquarters area."
#| fig-width: 9
#| fig-height: 4.5
fig,ax=plt.subplots(figsize=(9,4.5))
x=np.arange(len(items))
for code,offset,color,label in [(1,-.2,'#146b72','Headquarters area'),(2,.2,'#8bb7bc','Outside headquarters area')]:
 subset=df[df['q38']==code]
 values=[(subset.loc[subset[q].isin([1,2,3,4,5]),q]>=4).mean()*100 for q in items]
 bars=ax.bar(x+offset,values,width=.38,color=color,label=f'{label} (n={len(subset)})')
 ax.bar_label(bars,fmt='%.1f',padding=3,fontsize=9)
ax.set_xticks(x,list(items.values()))
ax.set_ylabel('Agree or strongly agree (%)')
ax.set_ylim(0,115)
ax.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,1.15),ncol=2)
fig.tight_layout()
plt.show()
```

### Interpretation

The comparison uses Q38: 1 = lives in the headquarters area and 2 = does not. Percentages use valid item responses within each group. Differences are descriptive and have not been tested for statistical significance. The groups may also differ on unmeasured characteristics.

## Row

### Detailed service measures

```{python}
#| label: service-table
show=aw.copy()
for col in ['Used','Aware, unused','Unaware']:
 show[col]=show[col].map(lambda v:f'{v:.1f}%')
display(show.set_index('Question'))
```

# Methods {#methods}

## Row

### Data provenance and scope

The dashboard uses `data/case31.csv`, an unchanged copy of `YL_Case31_cleaned_preview.csv` from my earlier Case 31 preparation assignment. It is a classroom dataset, not live client information. The analysis uses original question columns (`q3`–`q6`, `q13`–`q26`, and `q38`), rather than the added reversed columns.

[Source CSV and preparation files](https://github.com/erttbx/-Data-Preparation-with-Case-31) · [Questionnaire and case description](https://github.com/erttbx/-Data-Preparation-with-Case-31/blob/main/Case%2031%20-%20Employees%20Federal%20Credit%20Union.PDF)

The supplied file has **128 records**. The textbook narrative on printed page 706 describes 125 returned questionnaires and two exclusions. That narrative would imply 123 usable cases. I retain the provided file for this practice dashboard and report its actual size; I do not silently remove five records without a documented rule.

### Measures and denominators

- **Employee agreement (Q3–Q6):** responses 4 or 5 divided by responses 1–5, multiplied by 100. Higher agreement is more favorable.
- **Service awareness/use (Q13–Q26):** 1 = aware and used, 2 = aware but not used, 3 = unaware. Each percentage uses valid responses 1–3 for that service.
- **Location (Q38):** 1 = headquarters area; 2 = outside. Group comparisons require a valid location and a valid employee-item response.
- Invalid or missing item values are excluded only from the affected measure. No imputation or survey weights are used.

## Row

### Quality checks

```{python}
#| label: quality-table
checks=[]
for q in [*items,*services,'q38']:
 allowed=[1,2] if q=='q38' else ([1,2,3] if q in services else [1,2,3,4,5])
 checks.append({'Question':q,'Valid':int(df[q].isin(allowed).sum()),
 'Missing':int(df[q].isna().sum()),
 'Invalid, nonmissing':int((df[q].notna() & ~df[q].isin(allowed)).sum())})
display(pd.DataFrame(checks).set_index('Question'))
assert len(df)==128
assert np.allclose(aw[['Used','Aware, unused','Unaware']].sum(axis=1),100)
assert emp['Agree / strongly agree (%)'].between(0,100).all()
```

### Reproducibility and limitations

This dashboard is rendered from executable Python chunks in `dashboard.qmd`. To reproduce it, install Python dependencies from `requirements.txt` and run `quarto render` from the project folder. All charts and tables are recalculated from the included CSV.

The dataset is cross-sectional, the supplied file and case narrative disagree on sample size, and no population weighting is available. Associations and awareness gaps do not demonstrate causal effects or expected campaign returns. The unusually high unawareness for regular share accounts should be checked against the original coding before operational use.

[Quarto dashboard documentation](https://quarto.org/docs/dashboards/) · [Return to Home](index.html)
