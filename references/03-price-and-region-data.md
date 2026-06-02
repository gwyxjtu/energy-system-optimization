# 价格体系与区域数据

本文档整理了全国31省份的能源价格数据和负荷/光伏数据索引。

## 一、能源价格体系

### 1.1 分时电价（TOU - Time of Use）

分时电价按24小时设置，典型模式：

| 时段 | 类型 | 价格范围（元/kWh） |
|------|------|-------------------|
| 0:00-6:00 | 谷时 | 0.25-0.40 |
| 6:00-8:00 | 平时 | 0.50-0.65 |
| 8:00-11:00 | 峰时 | 0.65-0.85 |
| 11:00-14:00 | 平时 | 0.50-0.65 |
| 14:00-17:00 | 峰时 | 0.65-0.85 |
| 17:00-21:00 | 尖峰 | 0.85-1.20 |
| 21:00-24:00 | 平时 | 0.50-0.65 |

### 1.2 各省默认电价

```json
{
  "default_TOU": [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 
                  0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]
}
```

### 1.3 能源价格默认值

| 价格类型 | 符号 | 默认值 | 单位 |
|----------|------|--------|------|
| 分时电价 | TOU_power | [0.5×24] | 元/kWh |
| 售电价格 | p_sell_price | 0 | 元/kWh |
| 售热价格 | g_price | 5.4 | 元/kWh |
| 售冷价格 | q_price | 9.5 | 元/kWh |
| 氢气价格 | h_price | 20.0 | 元/kg |
| 氢气售价 | h_sell_price | 15.0 | 元/kg |
| 天然气价格 | g_gas_price | 5.0 | 元/kg |

---

## 二、全国31省份数据索引

### 2.1 华北地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 北京市 | ./data/solar/Beijing_pv.csv | {Type}_Beijing | [0.6496,0.6496,0.6496,0.6496,0.2944,0.2944,0.2944,0.2944,0.6641,0.6641,0.6641,0.6496,0.6496,0.2944,0.2944,0.2944,0.2944,0.6496,0.6496,0.6641,0.6641,0.6641,0.6641,0.6641] |
| 天津市 | ./data/solar/Tianjin_pv.csv | {Type}_Tianjin | 同上 |
| 河北省 | ./data/solar/Hebei_Shijiazhuang_pv.csv | {Type}_Hebei_Shijiazhuang | 同上 |
| 山西省 | ./data/solar/Shanxi_Taiyuan_pv.csv | {Type}_Shanxi_Taiyuan | 同上 |
| 内蒙古自治区 | ./data/solar/Neimeng_Huhehaote_pv.csv | {Type}_Neimeng_Huhehaote | 同上 |

### 2.2 东北地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 辽宁省 | ./data/solar/Liaoning_Dalian_pv.csv | {Type}_Liaoning_Dalian | 同上 |
| 吉林省 | ./data/solar/Jilin_Changchun_pv.csv | {Type}_Jilin_Changchun | 同上 |
| 黑龙江省 | ./data/solar/Heilongjiang_Haerbin_pv.csv | {Type}_Heilongjiang_Haerbin | 同上 |

### 2.3 华东地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 上海市 | ./data/solar/Shanghai_pv.csv | {Type}_Shanghai | 同上 |
| 江苏省 | ./data/solar/Jiangsu_Nanjing_pv.csv | {Type}_Jiangsu_Nanjing | 同上 |
| 浙江省 | ./data/solar/Zhejiang_Hangzhou_pv.csv | {Type}_Zhejiang_Hangzhou | 同上 |
| 安徽省 | ./data/solar/Anhui_Hefei_pv.csv | {Type}_Anhui_Hefei | 同上 |
| 福建省 | ./data/solar/Fujian_Xiamen_pv.csv | {Type}_Fujian_Xiamen | 同上 |
| 江西省 | ./data/solar/Jiangxi_Nanchang_pv.csv | {Type}_Jiangxi_Nanchang | 同上 |
| 山东省 | ./data/solar/Shandong_Qingdao_pv.csv | {Type}_Shandong_Qingdao | 同上 |

### 2.4 华中地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 河南省 | ./data/solar/Henan_Zhengzhou_pv.csv | {Type}_Henan_Zhengzhou | 同上 |
| 湖北省 | ./data/solar/Hubei_Wuhan_pv.csv | {Type}_Hubei_Wuhan | 同上 |
| 湖南省 | ./data/solar/Hunan_Changsha_pv.csv | {Type}_Hunan_Changsha | 同上 |

### 2.5 华南地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 广东省 | ./data/solar/Guangdong_Shenzhen_pv.csv | {Type}_Guangdong_Shenzhen | 同上 |
| 广西壮族自治区 | ./data/solar/Guangxi_Guilin_pv.csv | {Type}_Guangxi_Guilin | 同上 |
| 海南省 | ./data/solar/Hainan_Haikou_pv.csv | {Type}_Hainan_Haikou | 同上 |

### 2.6 西南地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 重庆市 | ./data/solar/Chongqing_pv.csv | {Type}_Chongqing | 同上 |
| 四川省 | ./data/solar/Sichuan_Chengdu_pv.csv | {Type}_Sichuan_Chengdu | 同上 |
| 贵州省 | ./data/solar/Guizhou_Guiyang_pv.csv | {Type}_Guizhou_Guiyang | 同上 |
| 云南省 | ./data/solar/Yunnan_Kunming_pv.csv | {Type}_Yunnan_Kunming | 同上 |
| 西藏自治区 | ./data/solar/Xizang_Lasa_pv.csv | {Type}_Xizang_Lasa | 同上 |

### 2.7 西北地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 陕西省 | ./data/solar/Shanxi_Xian_pv.csv | {Type}_Shaanxi_Xian | 同上 |
| 甘肃省 | ./data/solar/Gansu_Tianshui_pv.csv | {Type}_Gansu_Tianshui | 同上 |
| 青海省 | ./data/solar/Qinghai_Xining_pv.csv | {Type}_Qinghai_Xining | 同上 |
| 宁夏回族自治区 | ./data/solar/Ningxia_Yinchuan_pv.csv | {Type}_Ningxia_Yinchuan | 同上 |
| 新疆维吾尔自治区 | ./data/solar/Xinjiang_Wulumuqi_pv.csv | {Type}_Xinjiang_Wulumuqi | 同上 |

### 2.8 港澳地区

| 省份 | 光伏数据路径 | 负荷数据前缀 | 分时电价（元/kWh） |
|------|-------------|-------------|-------------------|
| 香港特别行政区 | ./data/solar/Hongkong_pv.csv | {Type}_Hongkong | 同上 |
| 澳门特别行政区 | ./data/solar/Aomen_pv.csv | {Type}_Aomen | 同上 |

---

## 三、负荷数据说明

### 3.1 建筑类型

| 类型代码 | 类型名称 | 典型负荷特征 |
|----------|----------|-------------|
| Apartment | 公寓 | 早晚高峰，夜间低谷 |
| Hotel | 酒店 | 全天较高，午后高峰 |
| Restaurant | 餐厅 | 午晚高峰，夜间低谷 |
| Office | 办公楼 | 白天高峰，夜间低谷 |

### 3.2 负荷数据文件格式

文件命名：`{建筑类型}_{省份}_{城市}_load.csv`

示例：`Hotel_Shaanxi_Xian_load.csv`

CSV列：
- `Electricity Load [kwh]`：逐时电负荷（8760小时）
- `Heating Load [kwh]`：逐时热负荷
- `Cooling Load [kwh]`：逐时冷负荷
- `Environment:Site Direct Solar Radiation Rate per Area [W/m2](Hourly)`：逐时太阳辐射强度

### 3.3 负荷缩放

原始负荷数据需要根据用户指定的峰值进行缩放：

```python
p_load = raw_load['Electricity Load [kwh]'] / max(raw_load['Electricity Load [kwh]']) * p_max
g_load = raw_load['Heating Load [kwh]'] / max(raw_load['Heating Load [kwh]']) * g_max
q_load = raw_load['Cooling Load [kwh]'] / max(raw_load['Cooling Load [kwh]']) * q_max
```

---

## 四、光伏辐照数据说明

### 4.1 数据格式

文件命名：`{省份}_{城市}_pv.csv`

示例：`Shaanxi_Xian_pv.csv`

CSV列：
- 逐时太阳辐射强度（W/m²），8760小时

### 4.2 数据来源

典型气象年（TMY）数据，基于历史气象数据生成。

---

## 五、省份名称映射

注意省份名称的中英文映射：

| 中文 | 英文（拼音） | 说明 |
|------|-------------|------|
| 陕西 | Shaanxi | 双a，与山西区分 |
| 山西 | Shanxi | 单a |
| 内蒙古 | Neimeng | 简写 |
| 西藏 | Xizang | 拼音 |
| 新疆 | Xinjiang | 拼音 |

---

## 六、使用示例

### 6.1 加载某省数据

```python
# 加载陕西酒店负荷
load_path = "./data/load/Hotel_Shaanxi_Xian_load.csv"
load_data = pd.read_csv(load_path)

# 加载陕西光伏辐照
solar_path = "./data/solar/Shaanxi_Xian_pv.csv"
solar_data = pd.read_csv(solar_path)

# 缩放负荷
p_load = load_data['Electricity Load [kwh]'] / max(load_data['Electricity Load [kwh]']) * 300  # 电负荷峰值300kW
g_load = load_data['Heating Load [kwh]'] / max(load_data['Heating Load [kwh]']) * 4000  # 热负荷峰值4000kW
q_load = load_data['Cooling Load [kwh]'] / max(load_data['Cooling Load [kwh]']) * 2000  # 冷负荷峰值2000kW
r_solar = solar_data['solar_radiation']  # 太阳辐射强度
```

### 6.2 设置分时电价

```python
# 陕西分时电价
TOU_power = [0.6496, 0.6496, 0.6496, 0.6496, 0.2944, 0.2944, 0.2944, 0.2944,
             0.6641, 0.6641, 0.6641, 0.6496, 0.6496, 0.2944, 0.2944, 0.2944,
             0.2944, 0.6496, 0.6496, 0.6641, 0.6641, 0.6641, 0.6641, 0.6641]
```
