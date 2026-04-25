

# ============ STEP 1: Import Required Libraries ============
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# ============ STEP 2: Load and Inspect the Data ============

def load_insurance_data(file_path='insurance.csv'):
 
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully!")
        print(f"Dataset shape: {df.shape}")
        print(f"\nFirst 5 rows:")
        print(df.head())
        print(f"\n Dataset Info:")
        print(df.info())
        print(f"\n Basic Statistics:")
        print(df.describe())
        return df
    except FileNotFoundError:
        print(" File not found. Creating a sample dataset for demonstration...")
        return create_sample_data()

def create_sample_data():

    np.random.seed(42)
    n_samples = 200
    
    data = {
        'age': np.random.randint(18, 65, n_samples),
        'sex': np.random.choice(['female', 'male'], n_samples),
        'bmi': np.random.uniform(18.5, 40, n_samples).round(2),
        'children': np.random.randint(0, 5, n_samples),
        'smoker': np.random.choice(['yes', 'no'], n_samples),
        'region': np.random.choice(['northeast', 'northwest', 'southeast', 'southwest'], n_samples),
        'charges': np.random.uniform(1000, 50000, n_samples).round(2)
    }
    
    df = pd.DataFrame(data)
    return df

# Load the data
df = load_insurance_data()

# ============ STEP 3: Data Cleaning ============
def clean_insurance_data(df):

    print("\n STEP 3: Data Cleaning")
    print("=" * 50)
    
    # Check for missing values
    print("Checking for missing values...")
    print(df.isnull().sum())
    
    # Fill missing values if any (using median for numerical, mode for categorical)
    for col in df.columns:
        if df[col].isnull().any():
            if df[col].dtype in ['int64', 'float64']:
                df[col].fillna(df[col].median(), inplace=True)
                print(f"   • Filled missing values in '{col}' with median: {df[col].median():.2f}")
            else:
                df[col].fillna(df[col].mode()[0], inplace=True)
                print(f"   • Filled missing values in '{col}' with mode: {df[col].mode()[0]}")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"\n Checking for duplicates: {duplicates} found")
    if duplicates > 0:
        df.drop_duplicates(inplace=True)
        print(f"   • Removed {duplicates} duplicate rows")
    
    # Check for outliers in charges using IQR method
    Q1 = df['charges'].quantile(0.25)
    Q3 = df['charges'].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df[(df['charges'] < lower_bound) | (df['charges'] > upper_bound)].shape[0]
    print(f"\n Outliers detected in 'charges': {outliers} ({(outliers/len(df)*100):.1f}%)")
    
    return df

# Clean the data
df = clean_insurance_data(df)

# ============ STEP 4: Encode Categorical Variables ============
def encode_categorical_variables(df):
    """
    Encode categorical variables according to the project specifications
    """
    print("\nSTEP 4: Encoding Categorical Variables")
    print("=" * 50)
    
    # Create a copy to preserve original data
    df_encoded = df.copy()
    
    # Encode gender (sex) as per project spec
    gender_mapping = {'female': 1, 'male': 2}
    df_encoded['sex'] = df_encoded['sex'].map(gender_mapping)
    print(f"✓ Encoded 'sex': {gender_mapping}")
    
    # Encode smoker as per project spec
    smoker_mapping = {'yes': 1, 'no': 2}
    df_encoded['smoker'] = df_encoded['smoker'].map(smoker_mapping)
    print(f"✓ Encoded 'smoker': {smoker_mapping}")
    
    # Encode region as per project spec
    region_mapping = {
        'northwest': 1,
        'northeast': 2,
        'southwest': 3,
        'southeast': 4
    }
    df_encoded['region'] = df_encoded['region'].map(region_mapping)
    print(f"✓ Encoded 'region': {region_mapping}")
    
    # Verify encoding
    print(f"\n Encoding completed. Sample of encoded data:")
    print(df_encoded.head())
    
    return df_encoded

# Encode the data
df_encoded = encode_categorical_variables(df)




# input= [('scale',StandardScaler()),('polynomial',PolynomialFeatures(include_bias=False))]
# pipe = Pipeline(Input)
# Z= Z.astype(float)
# pipe.fit(Z,Y)
# ypipe= pipe.predict(Z)
# print(r2_score(Y,ypipe))

# RidgeModel = Ridge(alpha=0.1)
# RidgeModel.fit(x_train,y_train) 
# yhat = RidgeModel.predict(x_test)
# print(r2_score(y_test,yhat))

# pr = PolynomialFeatures(degree=2)
# x_train_pr = pr.fit_transform(x_train)
# x_test_pr = pr.fit_transform(x_test)
# RidgeModel.fit(x_train_pr,y_train)
# y_hat = RidgeModel.predict(x_test_pr)
# print(r2_score(y_test,y_hat))


