import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler,PolynomialFeatures
from sklearn.linear_model import LinearRegression

df = pd.read_csv(r'C:\Users\DELL\Downloads\kc_house_data.csv\kc_house_data.csv')
print(df.head())

## Question 2
print("\n 2")
print("Columns before dropping:", df.columns.tolist())

# Drop 'id' column
if 'id' in df.columns:
    df.drop('id', axis=1, inplace=True)

# Drop 'Unnamed: 0' if it exists
if 'Unnamed: 0' in df.columns:
    df.drop('Unnamed: 0', axis=1, inplace=True)

# Display statistical summary after dropping
print(df.describe())

print("number of NaN values for the column bedrooms :", df['bedrooms'].isnull().sum())
print("number of NaN values for the column bathrooms :", df['bathrooms'].isnull().sum())


# Replace missing values in bedrooms with mean
mean_bedrooms = df['bedrooms'].mean()
df['bedrooms'].replace(np.nan, mean_bedrooms, inplace=True)

# Replace missing values in bathrooms with mean
mean_bathrooms = df['bathrooms'].mean()
df['bathrooms'].replace(np.nan, mean_bathrooms, inplace=True)

print("number of NaN values for the column bedrooms after replacement:", df['bedrooms'].isnull().sum())
print("number of NaN values for the column bathrooms after replacement:", df['bathrooms'].isnull().sum())

# Module 3: Exploratory Data Analysis

# Question 3: Count houses with unique floor values
floor_counts = df['floors'].value_counts().to_frame()
print("Houses with unique floor values:")
print(floor_counts)

# Question 4: Boxplot to compare price outliers with/without waterfront
plt.figure(figsize=(10, 6))
sns.boxplot(x='waterfront', y='price', data=df)
plt.title('Price Distribution: Waterfront vs Non-Waterfront Properties')
plt.xlabel('Waterfront View (0=No, 1=Yes)')
plt.ylabel('Price')
plt.show()

print("\nFrom the boxplot, we can see that waterfront properties (waterfront=1)")
print("have more price outliers compared to non-waterfront properties.")


# Question 5: 
plt.figure(figsize=(10, 6))
sns.regplot(x='sqft_above', y='price', data=df, scatter_kws={'alpha':0.3})
plt.title('Relationship between sqft_above and Price')
plt.xlabel('Square Footage Above Ground')
plt.ylabel('Price')
plt.show()

print("\nFrom the regplot, we can see that sqft_above is positively correlated with price.")
print("As sqft_above increases, the price tends to increase.")

# Find feature most correlated with price (other than price itself)
df_numeric = df.select_dtypes(include=[np.number])
correlations = df_numeric.corr()['price'].sort_values(ascending=False)
print("\nTop 5 features most correlated with price:")
print(correlations[1:6])  # Skip the first one (price itself)



# Linear regression with 'long' feature (already provided)
X_long = df[['long']]
Y = df['price']
lm_long = LinearRegression()
lm_long.fit(X_long, Y)
r2_long = lm_long.score(X_long, Y)
print(f"R^2 using 'long' feature: {r2_long:.4f}")


# Question 6: Linear regression with 'sqft_living'
X_sqft_living = df[['sqft_living']]
lm_sqft_living = LinearRegression()
lm_sqft_living.fit(X_sqft_living, Y)
r2_sqft_living = lm_sqft_living.score(X_sqft_living, Y)
print(f"R^2 using 'sqft_living' feature: {r2_sqft_living:.4f}")

# Question 7: Linear regression with multiple features

print("###### 7 ######")
features = ["floors", "waterfront", "lat", "bedrooms", "sqft_basement", "view", 
            "bathrooms", "sqft_living15", "sqft_above", "grade", "sqft_living"]

X_multi = df[features]
lm_multi = LinearRegression()
lm_multi.fit(X_multi, Y)
r2_multi = lm_multi.score(X_multi, Y)
print(f"R^2 using multiple features: {r2_multi:.4f}")

#Question 8: Pipeline with scaling and polynomial features
Input = [('scale', StandardScaler()), 
         ('polynomial', PolynomialFeatures(include_bias=False)), 
         ('model', LinearRegression())]

pipe = Pipeline(Input)
pipe.fit(X_multi, Y)
r2_pipeline = pipe.score(X_multi, Y)
print(f"R^2 using pipeline with scaling and polynomial features: {r2_pipeline:.4f}")


# Module 5: Model Evaluation and Refinement
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.linear_model import Ridge

print("\nModule 5: Model Evaluation and Refinement")

# Split the data
features = ["floors", "waterfront", "lat", "bedrooms", "sqft_basement", "view", 
            "bathrooms", "sqft_living15", "sqft_above", "grade", "sqft_living"]

X = df[features]
Y = df['price']

x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.15, random_state=1)

print(f"Number of test samples: {x_test.shape[0]}")
print(f"Number of training samples: {x_train.shape[0]}")



# Question 9: Ridge regression with alpha=0.1
RidgeModel = Ridge(alpha=0.1)
RidgeModel.fit(x_train, y_train)
r2_ridge = RidgeModel.score(x_test, y_test)
print(f"R^2 for Ridge regression (alpha=0.1) on test data: {r2_ridge:.4f}")


# Question 10: Polynomial transform + Ridge regression
# Create polynomial features (degree=2)
poly = PolynomialFeatures(degree=2, include_bias=False)

# Transform training and testing data
x_train_poly = poly.fit_transform(x_train)
x_test_poly = poly.transform(x_test)

# Fit Ridge regression on polynomial features
RidgeModel_poly = Ridge(alpha=0.1)
RidgeModel_poly.fit(x_train_poly, y_train)
r2_ridge_poly = RidgeModel_poly.score(x_test_poly, y_test)
print(f"R^2 for Ridge regression on 2nd degree polynomial features (alpha=0.1): {r2_ridge_poly:.4f}")

# Compare all models
print("\n" + "="*50)
print("MODEL PERFORMANCE SUMMARY")
print("="*50)
print(f"1. Linear regression with 'long':                    {r2_long:.4f}")
print(f"2. Linear regression with 'sqft_living':            {r2_sqft_living:.4f}")
print(f"3. Linear regression with multiple features:        {r2_multi:.4f}")
print(f"4. Pipeline (scaling + polynomial):                 {r2_pipeline:.4f}")
print(f"5. Ridge regression (alpha=0.1):                    {r2_ridge:.4f}")
print(f"6. Ridge regression on polynomial features:         {r2_ridge_poly:.4f}")