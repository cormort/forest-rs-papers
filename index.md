# 森林遙測論文結構化摘要（2026-12-22）

[查詢論文](search.html)｜[每日新論文](daily/index.md)

**資料來源**：Google Scholar 當日要求人機驗證（HTTP 429），未能使用；改以 OpenAlex 開放學術索引搜尋「標題＋摘要」，中文論文另以網頁搜尋與華藝補充。這不等同 Scholar 的全文檢索結果，也不是完整的系統性回顧。

**檢索式調整**：主題 1 加入 UAV／drone 與 flowering；主題 3 加入 multispectral／hyperspectral 與 object-based；主題 4 加入 individual tree 與 stem volume。

**依據標示**：〔原文〕＝另從原文網頁或 PDF 查出感測器等細節（非通讀全文）；〔摘要〕＝只看到摘要。「未載明」＝所見資料沒有寫，不代表論文沒有。標題中譯為自譯（中文論文除外）。

---

## 主題一：多時期影像與開花物候

> 同時使用光達、多時期資料與開花物候的森林研究很少；以下多為相近研究，#3、#4 才用到光達。

### 1. Cost-effective and accurate monitoring of flowering across multiple tropical tree species over two years with a time series of high-resolution drone imagery and deep learning〔摘要〕

1. **論文資訊**：以高解析無人機時序影像與深度學習，低成本且準確地監測多種熱帶樹種兩年間的開花。Lee, C. K. F. 等（2023），*ISPRS Journal of Photogrammetry and Remote Sensing*。<https://doi.org/10.1016/j.isprsjprs.2023.05.022>
2. **樣區與感測器**：巴拿馬 Barro Colorado Island 50 ha 熱帶森林樣區；2018–2020 年每月無人機影像，解析度約 5 cm。
3. **方法**：ResNet50；以花、葉、枝、陰影四類訓練單一模型，五折交叉驗證，再於樹冠尺度比對。
4. **發現與精度**：OA 98.4%；花的使用者精度 95.3%、生產者精度 85.8%；樹冠尺度 r²：花 0.85、葉 0.84、枝 0.92、陰影 0.59。

### 2. Satellite prediction of forest flowering phenology〔摘要〕

1. **論文資訊**：以衛星預測森林開花物候。Dixon, D. J.、Callow, J. N.、Duncan, J. M. A. 等（2021），*Remote Sensing of Environment* 255, 112197。<https://doi.org/10.1016/j.rse.2020.112197>
2. **樣區與感測器**：西澳以 *Corymbia calophylla*（紅膠木 marri）為優勢的桉樹林；無人機影像作標記，PlanetScope 衛星時序作預測。解析度未載明。
3. **方法**：對綠色植被與乳白色花敏感的光譜指數時序特徵，配合機器學習模型，預測每日像元開花比例。
4. **發現與精度**：各樣區、各日期開花比例 RMSE <4%；非花期不易誤判為開花。

### 3. Chestnut cover automatic classification through LiDAR and Sentinel-2 multi-temporal data〔原文〕

1. **論文資訊**：以光達與 Sentinel-2 多時期資料自動分類栗樹覆蓋。Alonso, L.、Armesto, J.、Picos, J.（2020），*ISPRS Annals* V-3-2020, 425–430。<https://doi.org/10.5194/isprs-annals-v-3-2020-425-2020>
2. **樣區與感測器**：西班牙加利西亞的歐洲栗經營林；Leica ALS80 空載光達，0.5 點/m²，水平 RMSE 0.3 m、垂直 0.2 m；Sentinel-2，10–60 m。
3. **方法**：光達結合多時期光譜分類，比較不同物候期組合。分類器未查明。
4. **發現與精度**：3 月（落葉期）＋7 月（開花）＋9 月（展葉期）組合 OA 76%；與官方圖資套疊後再提升。

### 4. Plant area index estimation from UAV LiDAR time-series over cherry orchards〔摘要〕

1. **論文資訊**：以無人機光達時序推估櫻桃園植物面積指數。El Hajj, M. 等（2026），*Precision Agriculture* 27。<https://doi.org/10.1007/s11119-026-10408-8>
2. **樣區與感測器**：法國南部櫻桃園（非森林）；2022 年 2–12 月 14 期無人機光達，3,300 點/m²；以 LAI-2200 實測驗證。
3. **方法**：體素法計算植物面積指數（PAI）與單木垂直剖面。
4. **發現與精度**：1 m 體素最佳，R²=0.59、RMSE=0.50、偏差 0.07 m²/m²；0.7 m 體素 R²=0.51、RMSE=0.58。時序可呈現開花、展葉、成熟與衰老。

### 5. Feasibility of Detecting Plant Phenological Events Using Time-Series UAV Orthomosaics and Color-Based Z-Scores〔原文〕

1. **論文資訊**：以無人機時序正射影像與色彩 Z 分數偵測植物物候事件的可行性。Park, M. 等（2026），*Forests* 17, 196。<https://doi.org/10.3390/f17020196>
2. **樣區與感測器**：韓國國立樹木園 37 個木本分類群；2025 年 4–11 月 DJI Mavic 3 Multispectral（RTK），正射影像約 2.3 cm。
3. **方法**：RGB 計算亮度、GCC、RCC、GRVI，以 Z 分數判定訊號。
4. **發現與精度**：物候事件整體可偵測率 74.6%；開花 88.9%、秋季變色 100%；展葉等漸變事件較差。此為偵測率，不是分類 OA。

### 6. Identifying Spectral Characteristics of *Quercus hondae*, an Endangered Tree Species, Using Time-Series Imagery Acquired With an Unmanned Aerial Vehicle〔摘要〕

1. **論文資訊**：以無人機時序影像辨識瀕危樹種 *Quercus hondae* 的光譜特徵。Hashimoto, N.、Saino, R.、Murai, R. 等（2026），*Ecological Research* 41。<https://doi.org/10.1111/1440-1703.70120>
2. **樣區與感測器**：*Q. hondae* 與另外六種樹木；開花期與展葉期無人機多光譜時序。地點、型號與解析度未載明。
3. **方法**：動態時間校正（DTW）距離、趨勢濾波，以 ROC 曲線下面積（AUC）評估可分性。
4. **發現與精度**：開花期紅邊與近紅外反射率差異顯著，部分超過 0.08；反射率「變化量」通常比單期反射率更能區分。摘要未列 AUC 數值。

---

## 主題二：光達單木分割

### 7. A New Method for Segmenting Individual Trees from the Lidar Point Cloud〔摘要〕

1. **論文資訊**：由光達點雲分割單木的新方法。Li, W.、Guo, Q.、Jakubowski, M. K.、Kelly, M.（2012），*Photogrammetric Engineering & Remote Sensing* 78, 75–84。<https://doi.org/10.14358/pers.78.1.75>
2. **樣區與感測器**：美國加州內華達山脈混合針葉林；小光斑離散回波空載光達，點密度未載明。
3. **方法**：直接在點雲上分割，不依賴冠層高度模型（CHM）。
4. **發現與精度**：召回率 0.86、精確率 0.94、F-score 0.90。為本領域高被引的經典方法。

### 8. Individual tree segmentation of airborne and UAV LiDAR point clouds based on the watershed and optimized connection center evolution clustering〔摘要〕

1. **論文資訊**：以分水嶺與最佳化連接中心演化聚類分割空載及無人機光達單木。Li, Y. 等（2023），*Ecology and Evolution*。<https://doi.org/10.1002/ece3.10297>
2. **樣區與感測器**：中國塞罕壩 5 個樣地與歐洲阿爾卑斯山區 14 個公開樣地；空載／無人機光達，11–3,295 點/m²。
3. **方法**：均值漂移體素化＋分水嶺＋連接中心演化（CCE）聚類，與 11 種方法比較。
4. **發現與精度**：樹頂匹配率最高 0.92；樹高 R² 最高 0.94、RMSE 最低 0.6 m；坡地闊葉林中五項樹頂偵測指標平均高出其他方法至少 11%。

### 9. Individual tree segmentation from terrestrial LiDAR: Benchmarking and forest structural analysis〔摘要〕

1. **論文資訊**：地面光達單木分割：基準評測與林分結構分析。Kulicki, M. 等（2026 年 11 月線上；2027 年 1 月卷期），*ISPRS Journal of Photogrammetry and Remote Sensing* 243, 287–320。<https://doi.org/10.1016/j.isprsjprs.2026.11.002>
2. **樣區與感測器**：中歐多樣森林 272 個樣地、10,417 株人工分割樹木（TreeScanPL10K）；地面光達，評測點雲 2 cm。
3. **方法**：比較 treeX、RayExtract、TreeLearn、TreeAIBox、SegmentAnyTree、ForestFormer3D。
4. **發現與精度**：ForestFormer3D 平均 IoU 最高（0.76），其他深度學習 0.67–0.71，傳統演算法 0.60–0.62；針葉 0.70 優於闊葉 0.64；多層林冠最難分割。ForestFormer3D 每樣地約需 15 分鐘，最快的方法不到 1 分鐘。

### 10. Individual tree segmentation from UAV LiDAR data based on PointNet++ network〔原文〕

1. **論文資訊**：以 PointNet++ 網路分割無人機光達單木。Liu, H.、Jiang, Z.、Wang, Q.（2026），*Frontiers in Plant Science* 17。<https://doi.org/10.3389/fpls.2026.1985967>（2026 年 12 月另有一則 Correction，引用前請查看）
2. **樣區與感測器**：中國黑龍江帽兒山針闊混交林，約 7.5 ha；無人機光達平均 200 點/m²，並賦予 RGB。
3. **方法**：PointNet++ 加入通道注意力與反向殘差 MLP，先做針葉／闊葉／地面語意分割，再以局部最高點＋密度極大點定位並分層堆疊分割。
4. **發現與精度**：召回率 0.836、精確率 0.849、F1 0.843，優於分水嶺、距離法、均值漂移與 PointNet。

### 11. 基于树顶点多约束的地基点云热带红树林单木分割〔摘要〕

1. **論文資訊**：LIU Wangjun、CHEN Yiping、WANG Chaolei 等（2024 線上），《遥感学报》30(5), 1249–1261。<https://doi.org/10.11834/jrs.20244054>
2. **樣區與感測器**：中國海南 7 個紅樹林樣地；地面光達，點密度未載明。
3. **方法**：RandLA-Net 地面濾波與枝葉分離→連通域主幹分割→樹頂點多約束單木分割。
4. **發現與精度**：總體精度 0.87，大幅高於兩種經典演算法。

### 12. Individual tree segmentation for airborne LiDAR point cloud data using spectral clustering and supervoxel-based algorithm〔摘要，中文論文〕

1. **論文資訊**：以譜聚類與超體素演算法分割空載光達單木（中文為自譯，原中文題名未取得）。WANG Weiwei、PANG Yong 等（2022），《遥感学报》26(8), 1650–1661。<https://doi.org/10.11834/jrs.20220189>
2. **樣區與感測器**：中國黑龍江孟家崗林場；空載光達，點密度未載明。
3. **方法**：均值漂移體素化＋Nyström 近似譜聚類＋K-means。
4. **發現與精度**：犧牲約 5% 分割精度，效率提升約 96 倍；樹高 R²=0.86、RMSE=1.62 m。

### 13. 融合无人机与地面激光雷达点云的杉木单木参数提取：林龄依赖的精度制约与机理解释〔摘要〕

1. **論文資訊**：蔡健玮、秦馨悦、程威豪等（2026），《北京林业大学学报》48(8)。DOI：10.12171/j.1000-1522.20250369（[文章頁](https://j.bjfu.edu.cn/article/doi/10.12171/j.1000-1522.20250369)）
2. **樣區與感測器**：9 塊幼、中、成熟杉木人工林標準地；空載（ALS）＋地面（TLS）光達。點密度未載明。
3. **方法**：無標靶配準、比較最短路徑分割、廣義加性模型分析誤差。
4. **發現與精度**：融合點雲分割 F1 ≥0.961（單一 ALS ≥0.726）；樹高 R² 較 ALS、TLS 平均提升 0.11、0.10；胸徑 RMSE 幼齡 0.69 cm、中齡 1.73 cm；高鬱閉成熟林中，融合對胸徑幾乎沒有增益。

### 14. 融合无人机和地基激光雷达点云数据估测单木结构参数〔摘要〕

1. **論文資訊**：丁志文、邢艳秋、尹伯卿、郭振（2024），《森林工程》40(1), 142–151。<https://slgc.nefu.edu.cn/CN/Y2024/V40/I1/142>
2. **樣區與感測器**：蒙古櫟與樟子松樣地；無人機＋地面光達。點密度未載明。
3. **方法**：地面特徵與樹位配準、改良 K 均值層次聚類分割、最小平方擬合圓求胸徑、異速生長式求生物量。
4. **發現與精度**：蒙古櫟的樹高／胸徑／生物量 R²=0.84／0.93／0.91（RMSE 0.75 m／0.96 cm／26.31 kg）；樟子松 0.92／0.96／0.95（0.43 m／1.06 cm／26.12 kg）。

---

## 主題三：樹種分類（物件導向、紋理、光譜＋光達）

### 15. Object-Based Tree Species Classification Using Airborne Hyperspectral Images and LiDAR Data〔原文〕

1. **論文資訊**：以空載高光譜與光達進行物件導向樹種分類。Wu, Y.、Zhang, X.（2019 年 12 月），*Forests* 11, 32。<https://doi.org/10.3390/f11010032>
2. **樣區與感測器**：中國廣西界牌林場亞熱帶森林；LiCHy 系統：400–1000 nm 高光譜、RIEGL LMS-Q680i 全波形光達、0.2 m CCD；航高約 1,000 m。
3. **方法**：ICA、光譜指數（含新建 SL2）、八種紋理特徵（17×17 視窗最佳）、CHM；RF／遞迴特徵消除選特徵；KNN、SVM。
4. **發現與精度**：SVM 最佳，OA 94.68%、Kappa 0.937；只用 ICA 特徵時 OA 83.08%。

### 16. Object-Based Approach Using Very High Spatial Resolution 16-Band WorldView-3 and LiDAR Data for Tree Species Classification in a Broadleaf Forest in Quebec, Canada〔原文〕

1. **論文資訊**：以 16 波段 WorldView-3 與光達對加拿大魁北克闊葉林進行物件導向樹種分類。Varin, M.、Chalghaf, B.、Joanisse, G. D.（2020），*Remote Sensing* 12, 3092。<https://doi.org/10.3390/rs12183092>
2. **樣區與感測器**：魁北克闊葉林，11 樹種；WorldView-3 16 波段；Riegl Q-780 光達，10 點/m²。
3. **方法**：CHM 樹冠分割、240 個變數；比較 SVM、CART、RF、KNN、LDA，以及全域式與階層式分類。
4. **發現與精度**：RF 較佳。11 種全域 OA 75%、Kappa 0.72；針／闊 OA 99%、Kappa 0.97；針葉樹種 OA 94%、Kappa 0.93；闊葉樹種 OA 70%、Kappa 0.63（8 波段）。

### 17. Object-Based Tree Species Classification in Urban Ecosystems Using LiDAR and Hyperspectral Data〔原文〕

1. **論文資訊**：以光達與高光譜進行都市物件導向樹種分類。Zhang, Z. 等（2016），*Forests* 7, 122。<https://doi.org/10.3390/f7060122>
2. **樣區與感測器**：美國華盛頓大學植物園等兩處都市林，7 樹種；HyMap 高光譜 3 m；光達其中一區約 1 脈衝/m²，另一區 Optech ALTM 30/70。
3. **方法**：光達 CHM 物件分割樹冠，MNF 降至 20 波段；RF 與多類別分類器（MCC）。
4. **發現與精度**：MNF 後 RF OA 87.0%（Kappa 0.849）、MCC 88.9%（0.870）；用原始 118 波段時 RF 只有 46.3%、MCC 79.6%。

### 18. Tree Species Classification in a Madagascar Tropical Dry Forest Using Multi-Temporal UAV Multispectral Imagery and Machine Learning〔原文〕

1. **論文資訊**：以多時期無人機多光譜與機器學習分類馬達加斯加熱帶乾燥林樹種。Ramanamandimby, P. 等（2026），*Geomatics* 6, 118。<https://doi.org/10.3390/geomatics6050118>
2. **樣區與感測器**：Kirindy Mitea 國家公園 100 ha 樣區，6 樹種、230 株；DJI Phantom 4 Multispectral，GSD 11.3 cm，乾、濕兩季。
3. **方法**：人工圈繪樹冠；植生指數（CTVI、NDWI、KNDVI 等）＋**GLCM 紋理**＋DSM；RF、徑向 SVM。
4. **發現與精度**：RF OA 65.9%、Kappa 0.45、Macro-F1 0.40；SVM OA 59.1%、Kappa 0.33、Macro-F1 0.38；兩者差異不顯著（p=0.606），獨立測試僅 44 株。

### 19. Precise identification of individual tree species in urban areas with high canopy density by multi-sensor UAV data in two seasons〔摘要〕

1. **論文資訊**：以兩季多感測器無人機資料精確辨識高鬱閉都市區單木樹種。Man, Q. 等（2025），*International Journal of Digital Earth*。<https://doi.org/10.1080/17538947.2025.2496804>
2. **樣區與感測器**：高鬱閉都市區，14 樹種；兩季無人機高光譜、光達與可見光影像。規格未載明。
3. **方法**：光譜、結構、紋理特徵＋RF；像元與物件混合分類。
4. **發現與精度**：融合光譜與三維資訊、混合方法及兩季資料均顯著提高 OA；摘要未列數值。

### 20. Pixel- and object-based multispectral classification of forest tree species from small unmanned aerial vehicles〔摘要〕

1. **論文資訊**：以小型無人機多光譜影像進行像元式與物件式樹種分類。Franklin, S. E.（2018），*Journal of Unmanned Vehicle Systems* 6, 195–211。<https://doi.org/10.1139/juvs-2017-0022>
2. **樣區與感測器**：加拿大安大略省東部成熟針闊混合林，9 種商用樹種；無人機多光譜，規格未載明。
3. **方法**：像元式非監督／監督分類，對比 OBIA 樹冠分割＋機器學習。
4. **發現與精度**：像元式約 50–60%，物件式最高約 80%。

### 21. 机载高光谱与LiDAR单木树种分类精度的影响因素分析〔摘要〕

1. **論文資訊**：JIA Wen、PANG Yong、LI Zengyuan 等（2024 線上），《遥感学报》29(10), 2916–2932。<https://doi.org/10.11834/jrs.20244240>
2. **樣區與感測器**：塞罕壩機械林場大範圍人工林；多航帶空載高光譜＋光達，規格未載明。
3. **方法**：比較四種策略：BRDF 校正前後的植被指數、加樹高、再加單木冠層資訊。
4. **發現與精度**：單木分割資訊貢獻最大（+10.74%），BRDF 校正 +3.48%，CHM 僅 +0.67%。摘要未列最終 OA。

### 22. 联合无人机高光谱与激光雷达数据的森林树种识别〔摘要〕

1. **論文資訊**：褚昱凯、林文树（2026），《森林工程》42(1)。<https://doi.org/10.7525/j.issn.1006-8023.2026.01.002>
2. **樣區與感測器**：黑龍江尚志市帽兒山針闊混交林；無人機高光譜＋光達，規格未載明。
3. **方法**：由 CHM 取得單木資料；CNN-EGNet（CNN＋ECA-Net 注意力），對比 VGG16、VGG19、GoogLeNet。
4. **發現與精度**：OA 89.58%、Kappa 0.8661；較三種對照模型 OA 高 9.37%、5.20%、14.58%。

### 23. 无人机多光谱和LiDAR的红树林精细识别与生物量估算〔摘要〕

1. **論文資訊**：吴培强、任广波、张程飞、王浩、刘善伟、马毅（2022），《遥感学报》26(6), 1169–1181。<https://doi.org/10.11834/jrs.20221484>
2. **樣區與感測器**：廣西茅尾海紅樹林保護區；無人機多光譜＋光達，規格未載明。
3. **方法**：SVM 樹種分類；單木分層分區距離判別聚類分割；樹高、冠幅—生物量迴歸。
4. **發現與精度**：OA 90.69%；桐花樹生物量模型 R² 最高 0.83；樹高提取優於冠幅。

---

## 主題四：單木材積／蓄積量推估

> #26 估的是胸徑，#28 是樣區尺度，分別作為材積推估的前置步驟與尺度對照。

### 24. A multisource object-based upscaling framework for growing stock volume estimation integrating TLS, ALS, and orthophoto〔摘要〕

1. **論文資訊**：整合地面光達、空載光達與正射影像的物件式蓄積量升尺度架構。Ali, M.、Lohani, B.、Hollaus, M. 等（2026），*ISPRS Open Journal of Photogrammetry and Remote Sensing* 21, 100130。<https://doi.org/10.1016/j.ophoto.2026.100130>
2. **樣區與感測器**：多樹種異質森林（含桉樹）；674 株 TLS 參考材積，彙整為 320 個樹冠物件；ALS＋高解析正射影像，另比較 Sentinel-2、PlanetScope。地點與密度未載明。
3. **方法**：CHM＋正射影像圈繪樹冠；三階段特徵選擇；線性、SVR、RF、GBR、XGBoost。
4. **發現與精度**：物件式＋SVR 最佳，R²=0.87、RMSE=0.07 m³、rRMSE=23.8%；桉樹 R²=0.93、RMSE=0.04 m³；優於所有像元與網格式做法。

### 25. Accounting for terrain in neighborhood competition: fused UAV and backpack LiDAR for fine-scale volume estimation in Chinese fir plantations〔原文〕

1. **論文資訊**：考量地形的鄰木競爭：融合無人機與背負式光達精細推估杉木材積。Xu, T. 等（2026），*Frontiers in Forests and Global Change* 9。<https://doi.org/10.3389/ffgc.2026.1894535>
2. **樣區與感測器**：江西景德鎮 12 塊杉木純林；DJI M300 RTK＋Zenmuse L1，約 260 點/m²；GreenValley DGC50H 背負光達，約 27,096 點/m²。
3. **方法**：DEM 約束的 Voronoi–Delaunay 三維競爭指數；RF 等機器學習＋SHAP。
4. **發現與精度**：競爭指數由二維改三維後，整體 R² 0.74→0.85、RMSE 降 20.3%；高密度林分 R² 0.81→0.90、RMSE 降 42.8%。參考材積由實測胸徑、樹高代入材積式而得，並非伐倒木實測。

### 26. UAV-LiDAR and Machine Learning for Estimating Individual Tree Diameter at Breast Height in Chinese Fir Plantations Approaching Maturity〔原文〕

1. **論文資訊**：以無人機光達與機器學習推估近熟杉木單木胸徑。Li, J.、Xie, H.、Yi, H.、Lai, R.（2026），*Remote Sensing* 18, 3514。<https://doi.org/10.3390/rs18203514>
2. **樣區與感測器**：中國南方近熟杉木人工林 16 樣區、428 株參考木；DJI M300 RTK＋Zenmuse L1，航高 120 m，>100 點/m²。
3. **方法**：0.5／0.25／0.1 m CHM 分水嶺分割；反向傳播神經網路（BPNN）等模型，與樹高—冠幅異速式比較。
4. **發現與精度**：0.25 m CHM 最佳，召回率 94.86%、精確率 92.69%、F 93.76%；樹高 R²=0.802、RMSE=0.928 m；BPNN 胸徑 R²=0.662、RMSE=1.581 cm。

### 27. DeepTreeMeasurer: Toward Precise Deep Regression of Individual Tree Measurements From Large-Scale ULS Forest Data〔摘要〕

1. **論文資訊**：由大規模無人機光達資料精確深度迴歸單木量測值。Zhang, W.、Bryson, M.、Watt, M. S. 等（2026），*IEEE Transactions on Geoscience and Remote Sensing* 64, 1–17。<https://doi.org/10.1109/tgrs.2026.3669202>
2. **樣區與感測器**：紐西蘭 20 處人工林、林齡 3–26 年；無人機光達（ULS），點密度未載明。
3. **方法**：點雲骨幹網路＋人工光達特徵，多頭注意力與混合專家集成，端到端迴歸胸徑與材積。
4. **發現與精度**：材積 MAPE 10.021%（各樣區個別訓練）；胸徑 MAPE 個別訓練 7.426%、跨樣區合訓 7.97%、留一區測試 10.9%。

### 28. Integration of Multi-Sensor Data to Estimate Plot-Level Stem Volume Using Machine Learning Algorithms–Case Study of Evergreen Conifer Planted Forests in Japan〔摘要〕

1. **論文資訊**：整合多感測器與機器學習推估樣區材積：日本常綠針葉人工林案例。Iizuka, K. 等（2020），*Remote Sensing* 12, 1649。<https://doi.org/10.3390/rs12101649>
2. **樣區與感測器**：日本扁柏人工林；TLS（3.4 mm）、無人機影像（2.3–4.6 cm）、ALOS-2 PALSAR-2 與 Sentinel-1（10–25 m）。
3. **方法**：分水嶺樹冠分割；RF 迴歸與 SVR；10×10 m 樣區尺度。
4. **發現與精度**：RF R² 最高 0.665、RMSE 66.87 m³/ha（rRMSE 11.95%）；SVR R² 最高 0.519、RMSE 80.12 m³/ha。

### 29. 結合地面與無人空中載具光達推估大葉桃花心木人工林林分材積〔摘要〕

1. **論文資訊**：劉鎮毅、陳建璋、魏浚紘（2024），《航測及遙測學刊》29(2), 91–114。<https://doi.org/10.6574/JPRS.202406_29(2).0003>
2. **樣區與感測器**：臺灣雲林古坑大葉桃花心木平地人工林；地面＋無人機光達，規格未載明。
3. **方法**：點雲結合；建立樹高曲線式、地方材積式與空中材積式。
4. **發現與精度**：地面光達補胸徑與立木位置，無人機光達補樹高；單用無人機光達也能建立空中材積式。摘要未列 R²／RMSE。

### 30. 以手持式光達點雲技術建立花蓮平地造林烏心石單木材積推估式〔摘要〕

1. **論文資訊**：鍾智昕、林澤宇、林振榮（2024），《國立臺灣大學生物資源暨農學院實驗林研究報告》38(2), 75–88。<https://doi.org/10.6542/EFNTU.202406_38(2).0001>
2. **樣區與感測器**：臺灣花蓮烏心石平地人工林；手持式 SLAM 光達，規格未載明。
3. **方法**：Smalian 區分求積；最佳材積式 V = 0.00002 × DBH^1.82026 × TH^1.26940。
4. **發現與精度**：各材積推估方法無顯著差異（p=0.549）；光達略有高估傾向，但不顯著。

### 31. 地面光達於都市林木材積式之建構〔摘要〕

1. **論文資訊**：邱祈榮、鄧翔耀（2023），《航測及遙測學刊》28(3), 177–193。<https://doi.org/10.6574/JPRS.202309_28(3).0003>
2. **樣區與感測器**：臺灣都市林木；地面光達，規格未載明。
3. **方法**：TreeQSM 立體模型重建並建立材積式。
4. **發現與精度**：現地量測、點雲人工量測與 TreeQSM 的胸徑、樹高、主幹材積均無顯著差異。摘要未列 R²／RMSE。

---

## 綜合觀察

- **樹種分類**：#21 的比較顯示單木分割資訊增益最大（+10.74%），樹高僅 +0.67%；但 #15 認為樹高對部分闊葉樹種有幫助，效果依林相而異。
- **單木分割**：多層與闊葉林仍是主要難點（#9）；融合地面與空載光達可明顯改善分割（#13）。
- **蓄積量**：樹冠物件尺度優於像元與網格（#24）；多項研究的參考材積來自材積式或光達重建，R² 不宜與伐倒木實測直接比較。
- **研究缺口**：在本次檢索中，沒有看到把「光達單木分割＋多時期開花物候＋樹種分類＋單木材積」整合在同一流程的論文。
- 各篇樣區、樹種數與驗證方式不同，精度數字不能直接排名。

---

## 近 90 天其他新論文（僅列書目，未撰寫摘要）

- 2026-12-18｜A multi-platform, multi-modal dataset for multi-task forest inventory in southern China。*Scientific Data*。<https://doi.org/10.1038/s41597-026-09121-y>
- 2026-12-01｜CedarCypress3D: an annotated UAV-LiDAR dataset of individual trees in planted cedar and cypress forests。*Journal of Forest Research*。<https://doi.org/10.1080/13416979.2026.2770873>
- 2026-12-01｜MCSC-SAM: Progressive multi-modal prompt optimization for individual citrus tree segmentation in complex UAV orchards。*Smart Agricultural Technology*。<https://doi.org/10.1016/j.atech.2026.102825>
- 2026-11-20｜UAV LiDAR for accurate quantification of shelterbelt biomass: a reliable approach。*Agroforestry Systems*。<https://doi.org/10.1007/s10457-026-01747-6>
- 2026-11-19｜SCATR-ITS: a scalable transformer for large-area individual tree segmentation from LiDAR point clouds。*arXiv*。<https://doi.org/10.48550/arxiv.2611.26715>
- 2026-11-05｜Estimating aboveground biomass of Pinus tabuliformis using UAV-LiDAR at the site scale: A comparison of individual tree detection and diameter distribution approaches。*Forest Ecology and Management*。<https://doi.org/10.1016/j.foreco.2026.124406>
- 2026-11-04｜Automated tree segmentation for scalable terrestrial laser scanning-based biomass reference data: assessment of volumetric and allometric approaches。*Science of Remote Sensing*。<https://doi.org/10.1016/j.srs.2026.100538>
- 2026-10-31｜Estimating Crown–Stem Allometry from Segmented Handheld SLAM LiDAR: Sensitivity to the Treatment of Disconnected Components。*Remote Sensing*。<https://doi.org/10.3390/rs18213759>
- 2026-10-28｜BorFIT: a novel LiDAR-based training dataset for individual tree segmentation and species detection in northern boreal forests。*Earth system science data*。<https://doi.org/10.5194/essd-18-7763-2026>
- 2026-10-19｜TreeSegAgent: Agentic tree instance segmentation via a multi‐anchor pipeline。*Methods in Ecology and Evolution*。<https://doi.org/10.1111/2041-210x.70434>
- 2026-10-15｜Tree Species Classification in the Ningxiang Mining Area Using Integrated UAV Hyperspectral and LiDAR Data。*Communications in computer and information science*。<https://doi.org/10.1007/978-981-92-6621-0_4>
- 2026-10-13｜PLOT-LEVEL ABOVEGROUND BIOMASS ESTIMATION USING AIRBORNE LIDAR, INDIVIDUAL TREE SEGMENTATION, AND ALLOMETRIC MODELS。*來源未載明*。<https://doi.org/10.22533/at.ed.62326131013>
- 2026-10-12｜Optimizing UAV-LiDAR flight parameters for improved canopy penetration and structural metrics in agroforestry。*ISPRS Open Journal of Photogrammetry and Remote Sensing*。<https://doi.org/10.1016/j.ophoto.2026.100160>
- 2026-10-02｜ForestQuery: Boundary-Aware and Spatially Anchored Query Learning for Unified Forest Point Cloud Segmentation。*arXiv*。<https://doi.org/10.48550/arxiv.2610.03403>
- 2026-12-17｜Beyond the Numbers: What UAV LiDAR Reveals About the 3D Structure of Black Pine Forests in Korçë。*Zenodo (CERN European Organization for Nuclear Research)*。<https://doi.org/10.5281/zenodo.25341736>
- 2026-12-01｜Evaluating UAV-LiDAR and Machine Learning on Estimating Forest Structural Parameters across stand ages in Tropical Plantation Forests in Tanzania。*European Journal of Forest Engineering*。<https://doi.org/10.33904/ejfe.2010759>
- 2026-09-29｜Trained PointRend and GINE-XGB models for individual-tree crown segmentation, tree-species classification, and stem-volume estimation from UAV data。*Zenodo (CERN European Organization for Nuclear Research)*。<https://doi.org/10.5281/zenodo.23044828>

## 近一年其他中文相關論文（僅列書目，未撰寫摘要）

- 2026-09-09｜基于背包式激光雷达的单木地上生物量估算。*Xibei Nong-Lin Keji Daxue xuebao. Ziran kexue ban*。<https://doi.org/10.13207/j.jnwafu.2026.09.002>
- 2026-07-19｜基于超点聚类网络改进PointNet++的毛白杨人工林点云语义分割算法。*森林工程*。<https://doi.org/10.7525/j.issn.1006-8023.2026.04.011>
- 2026-05-24｜基于机载激光雷达点云数据的侧柏人工林地上碳储量估算。*山西大学学报：自然科学版*。<https://doi.org/10.13451/j.sxu.ns.2025072>
- 2026-05-19｜基于稀疏混合专家的优势树种分类方法。*森林工程*。<https://cjournal.hep.com.cn/1006-8023/CN/1271783430170796901>
- 2026-05-19｜基于树皮图像和轻量化深度学习算法的树种识别。*森林工程*。<https://cjournal.hep.com.cn/1006-8023/CN/1271783427607916846>
- 2026-03-24｜兴安落叶松天然次生林空间结构特征研究。*Xibei Nong-Lin Keji Daxue xuebao. Ziran kexue ban*。<https://doi.org/10.13207/j.jnwafu.2026.03.010>
- 2026-01-24｜输电走廊多植被地区典型树木种类智能识别方法。*自动化技术与应用*。<https://doi.org/10.20033/j.1003-7241.(2026)01-0069-05>
- 2026-01-24｜基于改进DenseNet的福建常见阔叶材显微识别研究。*Journal of Forestry Engineering*。<https://doi.org/10.13360/j.issn.2096-1359.202411020>
- 2026-01-24｜GEE遥感特征混合优选提升高海拔树种分类精度。*Beijing Linye Daxue xuebao*。<https://cjournal.hep.com.cn/1000-1522/CN/1242834665368183279>
- 2026-01-01｜机载激光雷达单木分割进展与展望。*建筑与工程*。<https://doi.org/10.65976/3078-8145.2026.01.018>
- 2026-01-01｜机器学习与面向对象技术相结合的山地树种遥感精细识别——以秦巴山地为例。*National Remote Sensing Bulletin*。<https://doi.org/10.11834/jrs.20265334>
- 2026-01-01｜MACSNet：基于不对称余弦卷积的多模态融合单木分割网络。*Laser & Optoelectronics Progress*。<https://doi.org/10.3788/lop261004>
- 2026-01-01｜基於深度學習的 3D 樹種分類-以臺灣肖楠造林地為例。*來源未載明*。<https://doi.org/10.6342/ntu202602754>
