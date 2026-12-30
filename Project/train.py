# 房价预测模型训练
# 本脚本将使用Kaggle房价预测竞赛的数据来训练一个房价预测模型。

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, KFold
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import ElasticNet, Lasso
import warnings
warnings.filterwarnings('ignore')

# 尝试导入XGBoost和LightGBM
try:
    import xgboost as xgb
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False
    print("XGBoost未安装，将不使用该模型")

try:
    import lightgbm as lgb
    LIGHTGBM_AVAILABLE = True
except ImportError:
    LIGHTGBM_AVAILABLE = False
    print("LightGBM未安装，将不使用该模型")

# 设置图形样式（不特别设置中文字体，使用英文显示）
plt.rcParams['axes.unicode_minus'] = False
sns.set_style("whitegrid")

# 1. 数据加载和初步探索
# 加载训练数据
train_data = pd.read_csv('./input/train.csv')
test_data = pd.read_csv('./input/test.csv')
sample_submission = pd.read_csv('./input/sample_submission.csv')

print("训练数据形状:", train_data.shape)
print("测试数据形状:", test_data.shape)
print("样本提交数据形状:", sample_submission.shape)

# 查看训练数据的基本信息
print(train_data.head())

# 查看目标变量的分布
plt.figure(figsize=(10, 6))
sns.histplot(train_data['SalePrice'], kde=True)
plt.title('House Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()

# 查看目标变量的统计信息
print(train_data['SalePrice'].describe())

# 对目标变量进行对数变换以使其更接近正态分布
train_data['SalePrice_Log'] = np.log1p(train_data['SalePrice'])

# 2. 数据预处理
# 合并训练集和测试集以便统一处理
all_data = pd.concat([train_data.drop(['SalePrice', 'SalePrice_Log'], axis=1), test_data], axis=0, ignore_index=True)
target = train_data['SalePrice_Log']  # 使用对数变换后的目标变量

print("合并后数据形状:", all_data.shape)

# 查看缺失值情况
missing_data = all_data.isnull().sum()
missing_data = missing_data[missing_data > 0].sort_values(ascending=False)
print("缺失值统计:")
print(missing_data)

# 处理缺失值 - 更精细的方法
# 对于数值型特征，根据数据描述用更合适的方法填充
numeric_features = all_data.select_dtypes(include=[np.number]).columns
categorical_features = all_data.select_dtypes(include=['object']).columns

# 根据数据描述处理缺失值
for feature in numeric_features:
    if all_data[feature].isnull().sum() > 0:
        # 对于某些特征，缺失值可能表示没有该项（如PoolArea为0表示没有游泳池）
        if feature in ['LotFrontage']:
            # 使用中位数填充
            all_data[feature] = all_data[feature].fillna(all_data[feature].median())
        elif feature in ['GarageYrBlt']:
            # 车库年份缺失可能表示没有车库，用房屋建造年份填充
            all_data[feature] = all_data[feature].fillna(all_data['YearBuilt'])
        elif feature in ['MasVnrArea']:
            # 砌体贴面面积缺失表示没有贴面，用0填充
            all_data[feature] = all_data[feature].fillna(0)
        else:
            # 其他数值特征用0填充
            all_data[feature] = all_data[feature].fillna(0)

# 对于分类型特征，根据数据描述用更合适的方法填充
for feature in categorical_features:
    if all_data[feature].isnull().sum() > 0:
        # 对于某些特征，缺失值可能表示没有该项（如PoolQC为NA表示没有游泳池）
        if feature in ['PoolQC']:
            all_data[feature] = all_data[feature].fillna('None')
        elif feature in ['MiscFeature', 'Alley', 'Fence', 'FireplaceQu']:
            all_data[feature] = all_data[feature].fillna('None')
        elif feature in ['GarageType', 'GarageFinish', 'GarageQual', 'GarageCond']:
            all_data[feature] = all_data[feature].fillna('None')
        elif feature in ['BsmtQual', 'BsmtCond', 'BsmtExposure', 'BsmtFinType1', 'BsmtFinType2']:
            all_data[feature] = all_data[feature].fillna('None')
        elif feature in ['MasVnrType']:
            all_data[feature] = all_data[feature].fillna('None')
        elif feature in ['Electrical']:
            # 电气系统缺失用众数填充
            all_data[feature] = all_data[feature].fillna(all_data[feature].mode()[0])
        else:
            # 其他分类特征用None填充
            all_data[feature] = all_data[feature].fillna('None')

# 验证缺失值是否处理完毕
print("处理后的缺失值数量:", all_data.isnull().sum().sum())

# 对分类型特征进行标签编码
label_encoders = {}
for feature in categorical_features:
    le = LabelEncoder()
    all_data[feature] = le.fit_transform(all_data[feature].astype(str))
    label_encoders[feature] = le

print("编码后的数据形状:", all_data.shape)

# 3. 特征工程
# 添加一些可能有用的特征组合
all_data['TotalSF'] = all_data['TotalBsmtSF'] + all_data['1stFlrSF'] + all_data['2ndFlrSF']
all_data['TotalBath'] = all_data['FullBath'] + 0.5 * all_data['HalfBath'] + all_data['BsmtFullBath'] + 0.5 * all_data['BsmtHalfBath']
all_data['TotalPorchSF'] = all_data['OpenPorchSF'] + all_data['EnclosedPorch'] + all_data['3SsnPorch'] + all_data['ScreenPorch']
all_data['HasPool'] = all_data['PoolArea'].apply(lambda x: 1 if x > 0 else 0)
all_data['Has2ndFloor'] = all_data['2ndFlrSF'].apply(lambda x: 1 if x > 0 else 0)
all_data['HasGarage'] = all_data['GarageArea'].apply(lambda x: 1 if x > 0 else 0)
all_data['HasBsmt'] = all_data['TotalBsmtSF'].apply(lambda x: 1 if x > 0 else 0)
all_data['HasFireplace'] = all_data['Fireplaces'].apply(lambda x: 1 if x > 0 else 0)
all_data['HouseAge'] = all_data['YrSold'] - all_data['YearBuilt']
all_data['RemodAge'] = all_data['YrSold'] - all_data['YearRemodAdd']
all_data['GarageAge'] = all_data['YrSold'] - all_data['GarageYrBlt']
all_data['TotalRooms'] = all_data['TotRmsAbvGrd'] + all_data['FullBath'] + all_data['HalfBath']

# 添加更多特征
all_data['OverallGrade'] = all_data['OverallQual'] * all_data['OverallCond']
all_data['GarageGrade'] = all_data['GarageQual'] * all_data['GarageCond']
all_data['ExterGrade'] = all_data['ExterQual'] * all_data['ExterCond']
all_data['BsmtGrade'] = all_data['BsmtQual'] * all_data['BsmtCond']

# 分离处理后的训练集和测试集
X_train = all_data[:len(train_data)]
X_test = all_data[len(train_data):]
y_train = target

print("训练集形状:", X_train.shape)
print("测试集形状:", X_test.shape)

# 4. 模型训练
# 使用多个模型进行集成预测

# 模型1: 随机森林
rf_model = RandomForestRegressor(
    n_estimators=500,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# 模型2: 梯度提升回归
gb_model = GradientBoostingRegressor(
    n_estimators=1000,
    learning_rate=0.02,
    max_depth=4,
    max_features='sqrt',
    min_samples_leaf=15,
    min_samples_split=10,
    loss='huber',
    random_state=42
)

# 模型3: 弹性网络回归
en_model = ElasticNet(alpha=0.0005, l1_ratio=0.9, random_state=42)

# 模型4: Lasso回归
lasso_model = Lasso(alpha=0.0005, random_state=42)

# 模型5: XGBoost (如果可用)
if XGBOOST_AVAILABLE:
    xgb_model = xgb.XGBRegressor(
        n_estimators=2000,
        learning_rate=0.015,
        max_depth=4,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )

# 模型6: LightGBM (如果可用)
if LIGHTGBM_AVAILABLE:
    lgb_model = lgb.LGBMRegressor(
        n_estimators=2000,
        learning_rate=0.015,
        num_leaves=20,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )

# 训练模型
print("开始训练模型...")
rf_model.fit(X_train, y_train)
gb_model.fit(X_train, y_train)
en_model.fit(X_train, y_train)
lasso_model.fit(X_train, y_train)

if XGBOOST_AVAILABLE:
    xgb_model.fit(X_train, y_train)
    
if LIGHTGBM_AVAILABLE:
    lgb_model.fit(X_train, y_train)

print("模型训练完成")

# 在训练集上进行预测以评估模型
rf_train_pred = rf_model.predict(X_train)
gb_train_pred = gb_model.predict(X_train)
en_train_pred = en_model.predict(X_train)
lasso_train_pred = lasso_model.predict(X_train)

# 计算评估指标
rf_mse = mean_squared_error(y_train, rf_train_pred)
rf_rmse = np.sqrt(rf_mse)
rf_mae = mean_absolute_error(y_train, rf_train_pred)

gb_mse = mean_squared_error(y_train, gb_train_pred)
gb_rmse = np.sqrt(gb_mse)
gb_mae = mean_absolute_error(y_train, gb_train_pred)

en_mse = mean_squared_error(y_train, en_train_pred)
en_rmse = np.sqrt(en_mse)
en_mae = mean_absolute_error(y_train, en_train_pred)

lasso_mse = mean_squared_error(y_train, lasso_train_pred)
lasso_rmse = np.sqrt(lasso_mse)
lasso_mae = mean_absolute_error(y_train, lasso_train_pred)

print(f"随机森林模型在训练集上的评估指标:")
print(f"均方误差(MSE): {rf_mse:.4f}")
print(f"均方根误差(RMSE): {rf_rmse:.4f}")
print(f"平均绝对误差(MAE): {rf_mae:.4f}")

print(f"梯度提升模型在训练集上的评估指标:")
print(f"均方误差(MSE): {gb_mse:.4f}")
print(f"均方根误差(RMSE): {gb_rmse:.4f}")
print(f"平均绝对误差(MAE): {gb_mae:.4f}")

print(f"弹性网络模型在训练集上的评估指标:")
print(f"均方误差(MSE): {en_mse:.4f}")
print(f"均方根误差(RMSE): {en_rmse:.4f}")
print(f"平均绝对误差(MAE): {en_mae:.4f}")

print(f"Lasso模型在训练集上的评估指标:")
print(f"均方误差(MSE): {lasso_mse:.4f}")
print(f"均方根误差(RMSE): {lasso_rmse:.4f}")
print(f"平均绝对误差(MAE): {lasso_mae:.4f}")

if XGBOOST_AVAILABLE:
    xgb_train_pred = xgb_model.predict(X_train)
    xgb_mse = mean_squared_error(y_train, xgb_train_pred)
    xgb_rmse = np.sqrt(xgb_mse)
    xgb_mae = mean_absolute_error(y_train, xgb_train_pred)
    print(f"XGBoost模型在训练集上的评估指标:")
    print(f"均方误差(MSE): {xgb_mse:.4f}")
    print(f"均方根误差(RMSE): {xgb_rmse:.4f}")
    print(f"平均绝对误差(MAE): {xgb_mae:.4f}")

if LIGHTGBM_AVAILABLE:
    lgb_train_pred = lgb_model.predict(X_train)
    lgb_mse = mean_squared_error(y_train, lgb_train_pred)
    lgb_rmse = np.sqrt(lgb_mse)
    lgb_mae = mean_absolute_error(y_train, lgb_train_pred)
    print(f"LightGBM模型在训练集上的评估指标:")
    print(f"均方误差(MSE): {lgb_mse:.4f}")
    print(f"均方根误差(RMSE): {lgb_rmse:.4f}")
    print(f"平均绝对误差(MAE): {lgb_mae:.4f}")

# 5. 集成模型预测
# 使用加权平均进行模型集成，权重根据模型性能调整
if XGBOOST_AVAILABLE and LIGHTGBM_AVAILABLE:
    train_pred = (rf_train_pred * 0.1 + gb_train_pred * 0.15 + en_train_pred * 0.1 + lasso_train_pred * 0.05 +
                  xgb_train_pred * 0.3 + lgb_train_pred * 0.3)
elif XGBOOST_AVAILABLE:
    train_pred = (rf_train_pred * 0.15 + gb_train_pred * 0.2 + en_train_pred * 0.15 + lasso_train_pred * 0.1 +
                  xgb_train_pred * 0.4)
elif LIGHTGBM_AVAILABLE:
    train_pred = (rf_train_pred * 0.15 + gb_train_pred * 0.2 + en_train_pred * 0.15 + lasso_train_pred * 0.1 +
                  lgb_train_pred * 0.4)
else:
    train_pred = (rf_train_pred * 0.25 + gb_train_pred * 0.3 + en_train_pred * 0.25 + lasso_train_pred * 0.2)

ensemble_mse = mean_squared_error(y_train, train_pred)
ensemble_rmse = np.sqrt(ensemble_mse)
ensemble_mae = mean_absolute_error(y_train, train_pred)

print(f"集成模型在训练集上的评估指标:")
print(f"均方误差(MSE): {ensemble_mse:.4f}")
print(f"均方根误差(RMSE): {ensemble_rmse:.4f}")
print(f"平均绝对误差(MAE): {ensemble_mae:.4f}")

# 6. 特征重要性分析
# 获取特征重要性 (使用随机森林模型)
feature_importance = pd.DataFrame({
    'feature': X_train.columns,
    'importance': rf_model.feature_importances_
}).sort_values('importance', ascending=False)

# 显示前20个最重要的特征
top_features = feature_importance.head(20)
print("前20个最重要的特征:")
print(top_features)

# 可视化特征重要性
plt.figure(figsize=(10, 8))
sns.barplot(data=top_features, y='feature', x='importance')
plt.title('Top 20 Important Features')
plt.xlabel('Importance')
plt.ylabel('Features')
plt.show()

# 7. 测试集预测和结果提交
# 对测试集进行预测
rf_test_pred = rf_model.predict(X_test)
gb_test_pred = gb_model.predict(X_test)
en_test_pred = en_model.predict(X_test)
lasso_test_pred = lasso_model.predict(X_test)

# 集成模型预测
if XGBOOST_AVAILABLE and LIGHTGBM_AVAILABLE:
    xgb_test_pred = xgb_model.predict(X_test)
    lgb_test_pred = lgb_model.predict(X_test)
    test_pred = (rf_test_pred * 0.1 + gb_test_pred * 0.15 + en_test_pred * 0.1 + lasso_test_pred * 0.05 +
                 xgb_test_pred * 0.3 + lgb_test_pred * 0.3)
elif XGBOOST_AVAILABLE:
    xgb_test_pred = xgb_model.predict(X_test)
    test_pred = (rf_test_pred * 0.15 + gb_test_pred * 0.2 + en_test_pred * 0.15 + lasso_test_pred * 0.1 +
                 xgb_test_pred * 0.4)
elif LIGHTGBM_AVAILABLE:
    lgb_test_pred = lgb_model.predict(X_test)
    test_pred = (rf_test_pred * 0.15 + gb_test_pred * 0.2 + en_test_pred * 0.15 + lasso_test_pred * 0.1 +
                 lgb_test_pred * 0.4)
else:
    test_pred = (rf_test_pred * 0.25 + gb_test_pred * 0.3 + en_test_pred * 0.25 + lasso_test_pred * 0.2)

# 转换回原始价格范围 (指数变换)
final_pred = np.expm1(test_pred)

# 创建提交文件
submission = pd.DataFrame({
    'Id': test_data['Id'],
    'SalePrice': final_pred
})

# 保存提交文件
submission.to_csv('submission.csv', index=False)
print("预测结果已保存到 submission.csv")

# 显示提交文件的前几行
print(submission.head())

# 查看预测结果的分布
plt.figure(figsize=(10, 6))
sns.histplot(submission['SalePrice'], kde=True)
plt.title('Predicted House Price Distribution')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

print("模型训练和预测完成！")