# References

These links identify sources consulted for the calculations. No permission from the source owners was obtained for redistribution. Treat all third-party materials as references only. No third-party datasets, original test reports, second-by-second drive schedules or vehicle configuration files are included or offered under the project's MIT license. Check the applicable terms at the source before obtaining or reusing material. Some archival links may redirect or expire.

## Vehicle, test procedures and road comparison

1. Tesla China. [Model Y specifications](https://www.tesla.cn/modely), Long Range RWD, 19-inch and 20-inch wheels.
2. [Chinese vehicle catalogue, batch 23, entry 25](https://www.automds.cn/page148?article_id=32341), TSL6480BEVBR0. [Trim specifications](https://m.zhichepai.com/auto/7303/peizhi/225986).
3. Tesla, [EPA certification submission TTSLV00.0L1Y](https://www3.epa.gov/otaq/datafiles/CSI-TTSLV00.0L1Y.PDF#page=6), model year 2026. Pages 4, 6 and 7, test TTSL10090507. Road load and DC phase summaries. Search by report ID if redirected.
4. US EPA. [Dynamometer schedules](https://www.epa.gov/vehicle-and-fuel-emissions-testing/dynamometer-drive-schedules), UDDS and HWFET. [Multi-cycle testing](https://www.epa.gov/system/files/documents/2024-02/nvfel-ev-label-testing.pdf).
5. China light-duty vehicle test cycle, passenger cars, GB/T 38146.1-2019. [CLTC-P reference](https://github.com/muziing/CLTC/blob/main/data/CSV/CLTC-P-2019.csv) and [cross-check](https://github.com/MOTIVES-LAB/GECR_web/blob/main/data/CLTC_P.js).
6. National Laboratory of the Rockies. [FASTSim](https://github.com/NatLabRockies/fastsim), version 3.1.0. [Vehicle template](https://github.com/NatLabRockies/fastsim-vehicles/blob/4155663a92197e6decfe1d15d486fe6fb3d24ea6/v1/fastsim-3/bev/tesla/model-y-rwd/2022/base/r1.yaml), 2022 RWD. Wheel inertia and accessory load assumptions.
7. Zerofy. [Model Y Long Range RWD Juniper](https://zerofy.net/vehicles/Tesla_Model_Y_Long_Range_RWD_Juniper.html), Thailand, 19 °C. A third-party comparison.
8. [EV Database](https://ev-database.org/car/3120/Tesla-Model-Y-Long-Range-RWD) and [About:Energy LG M50](https://www.aboutenergy.io/voltt-battery-library/lg-m50). Related layouts and cell dimensions used for the volume proxy.

## Battery models and comparison studies

9. M. Ue (2025). [Current Status and Trends of Automotive Lithium-ion Batteries](https://doi.org/10.5796/electrochemistry.25-71009), [supplement](https://doi.org/10.50892/data.electrochemistry.29107493.v2). Source attribution for application years and estimates used in our own calculations. See the source for its [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) terms.
10. D. N. Hummes et al. (2023). [A comparative study of different battery geometries used in electric vehicles](https://doi.org/10.21712/lajer.2023.v10.n2.p94-114), section 3.2.4 and figure 11. Fixed battery mass.
11. Y. Shabeer (2026). [Aluminum-Air Batteries Across Scales](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/9c2160bd-65a7-4d93-bbc8-eaf72bb0b41f/content#page=87), University of Waterloo, chapter 3. Packaging limits.
12. BMW Group (2018). [BMW i3 and i3s, 120 Ah](https://www.press.bmwgroup.com/global/article/detail/T0284828EN/with-new-high-voltage-batteries-for-an-even-further-extended-range-and-retaining-characteristic-bmw-sporty-flair%3A-the-bmw-i3-120-ah-and-the-bmw-i3s-120-ah), three generations of battery upgrades.
13. [MOTIVES-LAB](https://github.com/MOTIVES-LAB/generalized-energy-consumption-evaluation-for-ev). Related real-world energy consumption research.
14. [CATL passenger-car announcement](https://www.catl.com/en/news/6811.html), [silicon design](https://pmc.ncbi.nlm.nih.gov/articles/PMC8443554/) and [experimental lithium metal cell](https://doi.org/10.1016/j.joule.2025.102302). The last two are separate from the historical series.
15. US DOE. [700 bar storage](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/24006-onboard-storage-cost-performance-status.pdf), [automotive fuel cells](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/20005-automotive-fuel-cell-targets-status.pdf). [Mirai study](https://www.osti.gov/pages/servlets/purl/1606353) and [Hyundai NEXO](https://www.hyundai.com/worldwide/en/newsroom/detail/0000001056). Illustrative hydrogen comparison.

## Application-level bibliography

The reference IDs appear in [cell_results.csv](batteries/cell_results.csv). Each entry links a calculation to the pages used for the cell or vehicle attribution. The year may refer to use in a vehicle, publication, testing or a manufacturer announcement.

| ID | Source | Related estimates |
|---|---|---|
| B001 | [www.nedo.go.jp](<https://www.nedo.go.jp/content/100873514.pdf#page=36>) | C001, C121, C122, C123, C124 |
| B002 | [pdf.dfcfw.com](<https://pdf.dfcfw.com/pdf/H3_AP201907171339241237_1.pdf#page=5>) | C002 |
| B003 | [pdf.dfcfw.com](<https://pdf.dfcfw.com/pdf/H3_AP202006021381704808_1.pdf#page=24>) | C003, C104, C105 |
| B004 | [www.jstage.jst.go.jp](<https://www.jstage.jst.go.jp/article/electrochemistry/advpub/0/advpub_25-71009/1/_pdf/-char/en#page=33>) | C004, C006, C007, C018, C019, C061, C065, C066, C067, C071, C072, C073 |
| B005 | [doi.org](<https://doi.org/10.50892/data.electrochemistry.29107493.v2>) | C004, C005, C006, C007, C014, C015, C017, C018, C019, C024, C025, C027, C028, C030, C031, C032, C035, C036, C039, C040, C042, C043, C045, C046, C048, C049, C050, C052, C055, C056, C061, C064, C065, C066, C067, C071, C072, C073, C103 |
| B006 | [doi.org](<https://doi.org/10.1016/j.electacta.2023.143341>) | C005 |
| B007 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/catl-tesla-model-3/>) | C008 |
| B008 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/catl-lotus-eletre-r/>) | C009 |
| B009 | [doi.org](<https://doi.org/10.1016/j.etran.2023.100305>) | C010, C011 |
| B010 | [lemonergy.com](<https://lemonergy.com/data/batteries/catl/mini-cooper-se-cell/>) | C010 |
| B011 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/catl-qilin-xiaomi-su7-ultra/>) | C012 |
| B012 | [www.catl.com](<https://www.catl.com/en/news/6811.html>) | C013 |
| B013 | [www.jstage.jst.go.jp](<https://www.jstage.jst.go.jp/article/electrochemistry/advpub/0/advpub_25-71009/1/_pdf/-char/en#page=32>) | C014, C015, C017, C045, C046, C048, C049, C050, C052, C055, C056, C064 |
| B014 | [ecodesignbatteries.eu](<https://ecodesignbatteries.eu/sites/ecodesignbatteries.eu/files/attachments/2019_08_16_Task%204_Technologies_final.pdf#page=43>) | C016, C047 |
| B015 | [downloads.regulations.gov](<https://downloads.regulations.gov/EPA-HQ-OAR-2022-0829-0774/attachment_2.pdf#page=3>) | C020 |
| B016 | [doi.org](<https://doi.org/10.1016/j.xcrp.2025.102453>) | C021, C097 |
| B017 | [www.batterydesign.net](<https://www.batterydesign.net/2026-byd-short-blade-2-0/>) | C022 |
| B018 | [media.byd.com](<https://media.byd.com/byd-breaksdown-finalbarriers-toelectrification-withblade-battery20-andflash-charging/?lang=eng>) | C022, C023 |
| B019 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/byd-blade-2-0/>) | C023 |
| B020 | [www.jstage.jst.go.jp](<https://www.jstage.jst.go.jp/article/electrochemistry/93/6/93_25-71009/_html/-char/en>) | C024, C025, C027, C028, C030, C031, C032, C035, C036, C039, C040, C042, C043 |
| B021 | [dea.lib.unideb.hu](<https://dea.lib.unideb.hu/server/api/core/bitstreams/5c5d0e3c-ca76-402d-9e89-4a2ffc1014cc/content#page=55>) | C026 |
| B022 | [mediatum.ub.tum.de](<https://mediatum.ub.tum.de/doc/1327434/1327434.pdf#page=56>) | C026 |
| B023 | [www.ricercasistemaelettrico.enea.it](<https://www.ricercasistemaelettrico.enea.it/archivio-documenti.html?catid=159&id=4176%3Ale-soluzioni-costruttive-della-alimentazione-elettrica-e-dellinterfaccia-di-ricarica-adottate-dai-produttori-di-veicoli-elettrici&task=download.send#page=46>) | C029 |
| B024 | [www.ricercasistemaelettrico.enea.it](<https://www.ricercasistemaelettrico.enea.it/archivio-documenti.html?catid=159&id=4176%3Ale-soluzioni-costruttive-della-alimentazione-elettrica-e-dellinterfaccia-di-ricarica-adottate-dai-produttori-di-veicoli-elettrici&task=download.send#page=48>) | C033, C034, C133, C134, C135, C136, C137, C139, C140, C141 |
| B025 | [ir.tesla.com](<https://ir.tesla.com/_flysystem/s3/sec/000156459016013195/tsla-10k_20151231-gen_0.pdf#page=6>) | C033 |
| B026 | [ir.tesla.com](<https://ir.tesla.com/_flysystem/s3/sec/000119312516747978/d273228d425-gen_0.pdf#page=1>) | C034 |
| B027 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/panasonic-tesla-model-3/>) | C037 |
| B028 | [pushevs.com](<https://pushevs.com/2018/01/29/2018-nissan-leaf-battery-real-specs/>) | C038 |
| B029 | [www.nationalacademies.org](<https://www.nationalacademies.org/read/26092/chapter/7>) | C038 |
| B030 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/panasonic-tesla-model-y/>) | C041 |
| B031 | [ntrs.nasa.gov](<https://ntrs.nasa.gov/api/citations/20110011197/downloads/20110011197.pdf#page=9>) | C044, C147 |
| B032 | [insideevs.com](<https://insideevs.com/news/327934/october-2015-plug-in-electric-vehicle-sales-report-card/>) | C047 |
| B033 | [www.lgensol.com](<https://www.lgensol.com/assets/file/202312_LGES_Commercial_EV_Catalog_en.pdf>) | C051, C054, C058, C063, C068, C069, C070, C075, C076, C077, C078 |
| B034 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/lg-chem-e63b/>) | C053 |
| B035 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/lg-chem-e61v/>) | C057 |
| B036 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/samsung-cs1200r/>) | C059 |
| B037 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/samsung-bmw-530e/>) | C060 |
| B038 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/lg-chem-e66a/>) | C062 |
| B039 | [lgx.com.ua](<https://lgx.com.ua/wp-content/uploads/2022/08/akkumulyatornyj-element-lg-chem-lgx-e66-himiya-nmc-36v-paket-emkost-66a-ch-razryad-3-5c-2000-cziklov-920gram.pdf#page=1>) | C062 |
| B040 | [www.lgensol.com](<https://www.lgensol.com/assets/file/LGES_spec_sheet_cells_2022.pdf>) | C074 |
| B041 | [www.master-instruments.com.au](<https://www.master-instruments.com.au/file/67273/1/Samsung-INR21700-50G.pdf>) | C079 |
| B042 | [osd.org.tr](<https://osd.org.tr/saved-files/PDF/2024/06/05/BOOK%20DIJITAL.pdf#page=209>) | C079 |
| B043 | [www.scribd.com](<https://www.scribd.com/document/907122535/A2MAC1-Cell-Report-BMW-i7-2023-Draft4-1>) | C080 |
| B044 | [www.lgensol.com](<https://www.lgensol.com/assets/file/LGES_Commercial_EV_Catalog_2024_en.pdf>) | C081, C082, C083, C084 |
| B045 | [www.lgensol.com](<https://www.lgensol.com/assets/file/LGES_spec_sheet_cells_2024.pdf>) | C081, C082, C083, C084 |
| B046 | [www.windenergy.nl](<https://www.windenergy.nl/index.php?Itemid=136&catid=11&id=2849&m=0&option=com_jdownloads&task=download.send#page=45>) | C085, C086, C087, C088, C089 |
| B047 | [www.windenergy.nl](<https://www.windenergy.nl/index.php?Itemid=136&catid=11&id=2849&m=0&option=com_jdownloads&task=download.send#page=29>) | C085, C086, C087, C088, C089 |
| B048 | [restservice.epri.com](<https://restservice.epri.com/publicdownload/TR-111162/0/Product#page=114>) | C090 |
| B049 | [doi.org](<https://doi.org/10.1016/S0378-7753(99)00167-6>) | C090, C091 |
| B050 | [ww2.arb.ca.gov](<https://ww2.arb.ca.gov/sites/default/files/classic/research/apr/reports/l787.pdf#page=38>) | C092 |
| B051 | [www.nrel.gov](<https://www.nrel.gov/docs/fy05osti/38538.pdf#page=5>) | C093, C095, C096 |
| B052 | [www.shoptronica.com](<https://www.shoptronica.com/ficheros/VL41M.pdf>) | C094 |
| B053 | [doi.org](<https://doi.org/10.1149/1945-7111/ad14d0>) | C097 |
| B054 | [www.batterydesign.net](<https://www.batterydesign.net/tesla-4680-cell-generation-2/>) | C098 |
| B055 | [www.sec.gov](<https://www.sec.gov/Archives/edgar/data/1318605/000162828024002390/tsla-20231231.htm>) | C098, C103 |
| B056 | [argez.de](<https://argez.de/wp-content/uploads/14_Referat-Dr-Joerg-Kuempers_33804.pdf#page=29>) | C099, C100, C101, C102 |
| B057 | [www.emove360.com](<https://www.emove360.com/wp-content/uploads/2019/10/AVL-Series-Battery-Benchmarking.pdf#page=10>) | C106, C107, C108 |
| B058 | [www.autohome.com.cn](<https://www.autohome.com.cn/news/201807/919502.html>) | C109, C110 |
| B059 | [pdf.dfcfw.com](<https://pdf.dfcfw.com/pdf/H3_AP202005291380606925_1.pdf#page=20>) | C111 |
| B060 | [auto.sina.cn](<https://auto.sina.cn/mp/zz/2020-06-05/detail-iircuyvi6920816.d.html>) | C111 |
| B061 | [www.quanchu.com.cn](<https://www.quanchu.com.cn/content/dam/sitebuilder/rxch/quanchu/2023/march/3-13/2023%E6%AF%94%E4%BA%9A%E8%BF%AA%E6%B1%BD%E8%BD%A6%E4%BC%81%E4%B8%9A%E7%A0%94%E7%A9%B6-2023-02-%E4%BC%81%E4%B8%9A%E7%A0%94%E7%A9%B6.pdf.coredownload.789344457.pdf#page=34>) | C112, C113, C114, C116 |
| B062 | [pdf.dfcfw.com](<https://pdf.dfcfw.com/pdf/H3_AP202205231567375301_1.pdf#page=17>) | C112, C113, C114 |
| B063 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/byd-blade-c102f/>) | C115 |
| B064 | [pushevs.com](<https://pushevs.com/2022/05/18/batteries-of-the-byd-dolphin-in-detail/>) | C115 |
| B065 | [pdf.dfcfw.com](<https://pdf.dfcfw.com/pdf/H3_AP202312201614550927_1.pdf#page=47>) | C116 |
| B066 | [batteryfinds.com](<https://batteryfinds.com/wp-content/uploads/2023/09/CATL-48Ah-3.7V-NMC-Prismatic-Cell-SpecificationDatasheet.pdf#page=6>) | C117 |
| B067 | [news.china.com.cn](<https://news.china.com.cn/txt/2017-09/20/content_41618556.htm>) | C117 |
| B068 | [m.juda.cn](<https://m.juda.cn/news/29097.html>) | C118 |
| B069 | [www.escn.com.cn](<https://www.escn.com.cn/news/show-955094.html>) | C118, C119, C142 |
| B070 | [www.escn.com.cn](<https://www.escn.com.cn/news/show-714454.html>) | C119 |
| B071 | [www.sciencedirect.com](<https://www.sciencedirect.com/science/article/pii/S2590116825000311>) | C120 |
| B072 | [www.researchgate.net](<https://www.researchgate.net/publication/391579006_Impedance-based_thermal_runaway_detection_and_temperature_estimation_for_single_and_parallel_connected_large-format_automotive_lithium-ion_batteries>) | C120 |
| B073 | [www.fm.tul.cz](<https://www.fm.tul.cz/files/pages/other/MTI/seminare/Sem_MTI_20150327_Jandura-uloziste-energie.pdf#page=16>) | C125 |
| B074 | [ia600801.us.archive.org](<https://ia600801.us.archive.org/1/items/scientific-american-1903-12-26/scientific-american-v89-n26-1903-12-26.pdf#page=3>) | C126 |
| B075 | [nnty.fun](<https://nnty.fun/downloads/books/survivorlibrary/library-scientific-american-%28series-2%29/scientific-american-1903-12-26-v89-n26.pdf#page=3>) | C126 |
| B076 | [www.w2agz.com](<https://www.w2agz.com/Library/Storage/EV%20Batteries/Kalhammer_2007_zev_panel_report.pdf#page=29>) | C127, C128 |
| B077 | [moodle2.units.it](<https://moodle2.units.it/pluginfile.php/753769/mod_resource/content/1/EnergyStorage%28KeithAdendorff%29.pdf#page=15>) | C129 |
| B078 | [pserc.asu.edu](<https://pserc.asu.edu/wp-content/uploads/sites/129/2026/06/T-34_Final-Report_Oct-2009.pdf#page=66>) | C130, C131, C132 |
| B079 | [www.evspecifications.com](<https://www.evspecifications.com/en/model/c24629>) | C133 |
| B080 | [www.evspecifications.com](<https://www.evspecifications.com/en/comparison/aa0988c4>) | C134, C135 |
| B081 | [www.evspecifications.com](<https://www.evspecifications.com/en/model/657d30>) | C136 |
| B082 | [www.evspecifications.com](<https://www.evspecifications.com/en/comparison/e4fa1a2c>) | C137, C139, C141 |
| B083 | [www.nedo.go.jp](<https://www.nedo.go.jp/content/100880493.pdf#page=72>) | C138 |
| B084 | [www.evspecifications.com](<https://www.evspecifications.com/en/comparison/f4d87da3>) | C140 |
| B085 | [mdpi-res.com](<https://mdpi-res.com/bookfiles/mono/9937/LithiumIon_Cells_Materials_and_Applications.pdf?v=1758071363#page=221>) | C143 |
| B086 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/panasonic-ncr2170-m/>) | C144 |
| B087 | [www.evspecifications.com](<https://www.evspecifications.com/en/comparison/d25d976a>) | C144 |
| B088 | [www.ricercasistemaelettrico.enea.it](<https://www.ricercasistemaelettrico.enea.it/archivio-documenti.html?catid=159&id=4176%3Ale-soluzioni-costruttive-della-alimentazione-elettrica-e-dellinterfaccia-di-ricarica-adottate-dai-produttori-di-veicoli-elettrici&task=download.send#page=50>) | C145 |
| B089 | [www.ricercasistemaelettrico.enea.it](<https://www.ricercasistemaelettrico.enea.it/archivio-documenti.html?catid=159&id=4176%3Ale-soluzioni-costruttive-della-alimentazione-elettrica-e-dellinterfaccia-di-ricarica-adottate-dai-produttori-di-veicoli-elettrici&task=download.send#page=36>) | C146 |
| B090 | [my.stust.edu.tw](<https://my.stust.edu.tw/sysdata/74/19374/doc/1440a2c5997808f6/attach/936764.pdf#page=22>) | C147 |
| B091 | [escholarship.org](<https://escholarship.org/content/qt3cp1t0bz/qt3cp1t0bz_noSplash_e6f239f17591c58a105fc4edeffaab14.pdf#page=37>) | C148, C149 |
| B092 | [www.batemo.com](<https://www.batemo.com/products/batemo-cell-explorer/samsung-cs0495rt001a/>) | C150 |
| B093 | [www.phmsa.dot.gov](<https://www.phmsa.dot.gov/hazmat/documents/offer/SP22042.pdf/offerserver/SP22042#page=3>) | C150 |
| B094 | [tayvoy.blog](<https://tayvoy.blog/wp-content/uploads/2026/02/samsung-inr21700-53g.pdf#page=2>) | C151 |
| B095 | [queenbattery.com.cn](<https://queenbattery.com.cn/index.php?controller=attachment&id_attachment=457#page=5>) | C151 |
| B096 | [www.mdpi.com](<https://www.mdpi.com/2313-0105/11/12/450>) | C152, C153, C154, C155 |
