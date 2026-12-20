# Menopause teaching figures

`gen.py` draws the original SVG figures used in the Menopause section of `education.html`.

    python3 tools-src/menopause-figures/gen.py assets/education/figures

The bar values in `mht-risks-benefits-50s.svg` come from Manson JE et al, JAMA 2013;310:1353-68, Figure 5 (intervention phase, ages 50-59): the printed difference per 10,000 person-years, multiplied by 0.5 to give cases per 1,000 women over 5 years. The four hazard ratios in the lower box are as listed in the Endocrine Society 2015 guideline figure legend and were not checked against the WHI online supplement. Change the data in `gen.py`, not the SVG.
