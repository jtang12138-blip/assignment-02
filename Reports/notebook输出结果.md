# notebook输出结果 — public text edition

Full paragraph/table text extracted from the final/source DOCX, not a rewritten report. Student IDs and private UM emails removed. Original pagination, embedded charts and layout are not reproduced. Academic claims retain their source status; see README for limitations.

1.raw_df.head()

Period

Hotel_Count

Occupancy_Rate

Accum_Occupancy

Visitor_Arrivals

Mainland_Visitors

HongKong_Visitors

Taiwan_Visitors

Overnight_Visitors

Stay_Mainland

Stay_HK

Stay_Taiwan

0

2017年1月

75

81.6

81.6

2876046

1997355

527218

84263

465551

1.1

0.9

1.2

1

2017年2月

76

86.5

83.9

2495196

1665220

501141

87010

387705

1.3

0.9

1.2

2

2017年3月

76

82.7

83.5

2501219

1655103

492215

84347

359039

1.3

0.9

1.0

3

2017年4月

75

86.1

84.2

2742799

1768603

608879

89567

371327

1.2

0.9

1.1

4

2017年5月

75

85.2

84.4

2570428

1702578

494446

89118

370945

1.3

0.9

1.2

2.# Create COVID stages

Year

Stage

0

2017

Pre-COVID

1

2017

Pre-COVID

2

2017

Pre-COVID

3

2017

Pre-COVID

4

2017

Pre-COVID

3.# Data overview

Hotel_Count

Occupancy_Rate

Accum_Occupancy

Visitor_Arrivals

Mainland_Visitors

HongKong_Visitors

Taiwan_Visitors

Overnight_Visitors

Stay_Mainland

Stay_HK

Stay_Taiwan

Date

Year

count

116.000000

116.000000

116.000000

1.160000e+02

1.160000e+02

116.000000

116.000000

116.000000

116.000000

116.000000

116.000000

116

116.000000

mean

88.517241

72.712069

72.700862

2.235338e+06

1.606828e+06

416671.870690

56447.043103

359227.525862

1.479310

1.428448

1.636207

2021-10-16 02:04:08.275862

2021.344828

min

75.000000

11.800000

22.800000

9.759000e+03

7.321000e+03

328.000000

152.000000

67.000000

0.900000

0.700000

0.800000

2017-01-01 00:00:00

2017.000000

25%

80.000000

52.200000

50.250000

7.395132e+05

6.767688e+05

58404.750000

6988.000000

204367.750000

1.200000

0.800000

1.100000

2019-05-24 06:00:00

2019.000000

50%

83.000000

85.750000

84.800000

2.742132e+06

1.885638e+06

539676.000000

73544.500000

413106.500000

1.300000

0.800000

1.200000

2021-10-16 12:00:00

2021.000000

75%

100.250000

90.225000

90.325000

3.148961e+06

2.288157e+06

601745.000000

87959.500000

471716.750000

1.400000

1.025000

1.525000

2024-03-08 18:00:00

2024.000000

max

106.000000

95.200000

93.100000

4.478073e+06

3.561667e+06

745282.000000

104833.000000

676417.000000

7.800000

24.500000

7.800000

2026-08-01 00:00:00

2026.000000

std

10.262200

24.929888

22.836769

1.252291e+06

8.796104e+05

254609.662755

37495.656756

181250.774223

0.934416

2.900879

1.116158

NaN

2.807144

图1

图2

图3

corr = raw_df[['Visitor_Arrivals', 'Occupancy_Rate']].corr()

Visitor_Arrivals

Occupancy_Rate

Visitor_Arrivals

1.000000

0.941768

Occupancy_Rate

0.941768

1.000000

图4

图5

Correlation Analysis

                  Visitor_Arrivals  Occupancy_Rate

Visitor_Arrivals          1.000000        0.941768

Occupancy_Rate            0.941768        1.000000
