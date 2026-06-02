# 数据映射关系

本文档包含负荷数据和光伏数据的映射关系，以及各省份的能源价格信息。

## 一、负荷数据映射

负荷数据文件命名规则：`{建筑类型}_{省份}_{城市}_load.csv`

建筑类型：
- Apartment: 公寓
- Hotel: 酒店
- Restaurant: 餐厅
- Office: 办公楼

### 各省份负荷数据文件

| 省份 | 文件名前缀 |
|------|-----------|
| 北京市 | Beijing |
| 天津市 | Tianjin |
| 河北省 | Hebei_Shijiazhuang |
| 山西省 | Shanxi_Taiyuan |
| 内蒙古自治区 | Neimeng_Huhehaote |
| 辽宁省 | Liaoning_Dalian |
| 吉林省 | Jilin_Changchun |
| 黑龙江省 | Heilongjiang_Haerbin |
| 上海市 | Shanghai |
| 江苏省 | Jiangsu_Nanjing |
| 浙江省 | Zhejiang_Hangzhou |
| 安徽省 | Anhui_Hefei |
| 福建省 | Fujian_Xiamen |
| 江西省 | Jiangxi_Nanchang |
| 山东省 | Shandong_Qingdao |
| 河南省 | Henan_Zhengzhou |
| 湖北省 | Hubei_Wuhan |
| 湖南省 | Hunan_Changsha |
| 广东省 | Guangdong_Shenzhen |
| 广西壮族自治区 | Guangxi_Guilin |
| 海南省 | Hainan_Haikou |
| 重庆市 | Chongqing |
| 四川省 | Sichuan_Chengdu |
| 贵州省 | Guizhou_Guiyang |
| 云南省 | Yunnan_Kunming |
| 西藏自治区 | Xizang_Lasa |
| 陕西省 | Shaanxi_Xian |
| 甘肃省 | Gansu_Tianshui |
| 青海省 | Qinghai_Xining |
| 宁夏回族自治区 | Ningxia_Yinchuan |
| 新疆维吾尔自治区 | Xinjiang_Wulumuqi |
| 香港特别行政区 | Hongkong |
| 澳门特别行政区 | Aomen |

---

## 二、光伏数据映射

光伏数据文件命名规则：`{省份}_{城市}_pv.csv`

### 各省份光伏数据文件

| 省份 | 光伏数据文件 |
|------|-------------|
| 安徽省 | Anhui_Hefei_pv.csv |
| 北京市 | Beijing_pv.csv |
| 福建省 | Fujian_Xiamen_pv.csv |
| 甘肃省 | Gansu_Tianshui_pv.csv |
| 广东省 | Guangdong_Shenzhen_pv.csv |
| 广西壮族自治区 | Guangxi_Guilin_pv.csv |
| 贵州省 | Guizhou_Guiyang_pv.csv |
| 海南省 | Hainan_Haikou_pv.csv |
| 河北省 | Hebei_Shijiazhuang_pv.csv |
| 黑龙江省 | Heilongjaing_Haerbin_pv.csv |
| 河南省 | Henan_Zhengzhou_pv.csv |
| 湖北省 | Hubei_Wuhan_pv.csv |
| 湖南省 | Hunan_Changsha_pv.csv |
| 吉林省 | Jilin_Changchun_pv.csv |
| 江苏省 | Jiangsu_Nanjing_pv.csv |
| 江西省 | Jiangxi_Nanchang_pv.csv |
| 辽宁省 | Liaoning_Dalian_pv.csv |
| 内蒙古自治区 | Neimeng_Huhehaote_pv.csv |
| 宁夏回族自治区 | Ningxia_Yinchuan_pv.csv |
| 青海省 | Qinghai_Xining_pv.csv |
| 山东省 | Shandong_Qingdao_pv.csv |
| 山西省 | Shanxi_Taiyuan_pv.csv |
| 陕西省 | Shanxi_Xian_pv.csv |
| 上海市 | Shanghai_pv.csv |
| 四川省 | Sichuan_Chengdu_pv.csv |
| 天津市 | Tianjin_pv.csv |
| 西藏自治区 | Xizang_Lasa_pv.csv |
| 新疆维吾尔自治区 | Xinjiang_Wulumuqi_pv.csv |
| 云南省 | Yunnan_Kunming_pv.csv |
| 浙江省 | Zhejiang_Hangzhou_pv.csv |
| 重庆市 | Chongqing_pv.csv |

---

## 三、默认能源价格

| 价格类型 | 默认值 | 单位 |
|----------|--------|------|
| 分时电价（谷时） | 0.2944 | 元/kWh |
| 分时电价（平时） | 0.6496 | 元/kWh |
| 分时电价（峰时） | 0.6641 | 元/kWh |
| 热价 | 24.75 | 元/kWh |
| 冷价 | 9.5 | 元/kWh |
| 氢气价格 | 20.0 | 元/kg |
| 售电价格 | 0 | 元/kWh |

### 分时电价时段

| 时段 | 小时 | 电价 (元/kWh) |
|------|------|---------------|
| 谷时 | 0-4时, 13-15时 | 0.2944 |
| 平时 | 4-8时, 11-13时, 15-17时 | 0.6496 |
| 峰时 | 8-11时, 17-21时 | 0.6641 |

---

## 四、数据文件格式

### 负荷数据CSV格式

列名：`Electricity Load [kwh]`, `Heating Load [kwh]`, `Cooling Load [kwh]`, `Environment:Site Direct Solar Radiation Rate per Area [W/m2](Hourly)`

行数：8760行（全年逐时数据）

### 光伏数据CSV格式

列名：`solar_radiation`

行数：8760行（全年逐时数据）

---

## 五、数据使用示例

```python
import pandas as pd
import numpy as np

def load_data(province, building_type, p_max, g_max, q_max):
    """加载负荷和光伏数据"""
    
    # 省份到文件名的映射
    province_files = {
        "甘肃省": "Gansu_Tianshui",
        "陕西省": "Shaanxi_Xian",
        # ... 其他省份
    }
    
    # 建筑类型映射
    building_types = {
        "公寓": "Apartment",
        "酒店": "Hotel",
        "餐厅": "Restaurant",
        "办公楼": "Office"
    }
    
    file_prefix = province_files.get(province, province)
    btype = building_types.get(building_type, building_type)
    
    # 加载负荷数据
    load_path = f"./data/load/{btype}_{file_prefix}_load.csv"
    load_data = pd.read_csv(load_path)
    
    # 提取并缩放负荷
    p_load = load_data['Electricity Load [kwh]'].values
    g_load = load_data['Heating Load [kwh]'].values
    q_load = load_data['Cooling Load [kwh]'].values
    r_solar_load = load_data['Environment:Site Direct Solar Radiation Rate per Area [W/m2](Hourly)'].values
    
    # 按峰值缩放
    p_load = p_load / max(p_load) * p_max if max(p_load) > 0 else p_load
    g_load = g_load / max(g_load) * g_max if max(g_load) > 0 else g_load
    q_load = q_load / max(q_load) * q_max if max(q_load) > 0 else q_load
    
    # 加载光伏数据
    solar_path = f"./data/solar/{file_prefix}_pv.csv"
    solar_data = pd.read_csv(solar_path)
    r_solar = solar_data['solar_radiation'].values
    
    return {
        'p_load': p_load.tolist(),
        'g_load': g_load.tolist(),
        'q_load': q_load.tolist(),
        'r_solar': r_solar.tolist()
    }
```
