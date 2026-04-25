# ===============================================
# SIMPLE DECISION TREE: Morning Person Classifier
# ===============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Set smaller figure size globally
plt.rcParams['figure.figsize'] = (10, 6)
plt.rcParams['font.size'] = 9

# 1. CREATE SIMPLE DATASET
np.random.seed(42)
n_samples = 500

# Simple features for morning person classification
data = {
    'wake_time': np.random.normal(7.5, 1.5, n_samples),  # Wake-up time (AM)
    'energy_morning': np.random.randint(1, 11, n_samples),  # 1-10 scale
    'energy_evening': np.random.randint(1, 11, n_samples),
    'coffee_cups': np.random.randint(0, 6, n_samples),  # Added coffee cups
}

df = pd.DataFrame(data)

# Create target: 1 = Morning Person, 0 = Not Morning Person
# Simple rule: wakes before 7:30 AM and has more morning energy
df['morning_person'] = ((df['wake_time'] < 7.5) & 
                        (df['energy_morning'] > df['energy_evening'])).astype(int)

# Add coffee influence: More coffee often means NOT morning person
# If drinks 4+ cups, 80% chance NOT morning person
coffee_influence = (df['coffee_cups'] >= 4).astype(int)
morning_prob = np.where(coffee_influence == 1, 0.2, 0.8)
coffee_effect = np.random.binomial(1, morning_prob, n_samples)
df['morning_person'] = df['morning_person'] & coffee_effect

print("📊 Dataset created!")
print(f"Morning people: {df['morning_person'].mean():.1%}")
print("\nFirst 5 rows:")
print(df.head())
print("-"*50)

# Show coffee statistics
print("\n☕ COFFEE CONSUMPTION ANALYSIS:")
print("="*40)
for cups in range(0, 6):
    subset = df[df['coffee_cups'] == cups]
    if len(subset) > 0:
        morning_pct = subset['morning_person'].mean() * 100
        count = len(subset)
        print(f"Coffee cups: {cups} | People: {count:3d} | "
              f"Morning people: {morning_pct:5.1f}%")

print("\n💡 Insight: More coffee → Less likely to be morning person!")

# 2. PREPARE DATA
X = df.drop('morning_person', axis=1)
y = df['morning_person']

# Split into train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining samples: {X_train.shape[0]}")
print(f"Test samples: {X_test.shape[0]}")
print("-"*50)

# 3. TRAIN DECISION TREE
print("🌳 Training Decision Tree...")
tree_model = DecisionTreeClassifier(
    max_depth=3,      # Simple tree, easy to understand
    random_state=42
)
tree_model.fit(X_train, y_train)

# 4. EVALUATE
y_pred = tree_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"✅ Model trained!")
print(f"Test Accuracy: {accuracy:.2%}")
print("\n📋 Performance Report:")
print(classification_report(y_test, y_pred, 
                          target_names=['Not Morning', 'Morning']))
print("-"*50)

# 5. VISUALIZE THE TREE - SMALLER VERSION
print("🌲 Visualizing Decision Tree...")
fig, ax = plt.subplots(figsize=(12, 6))
plot_tree(tree_model, 
          feature_names=X.columns,
          class_names=['Not Morning', 'Morning'],
          filled=True,
          rounded=True,
          fontsize=9,
          ax=ax)
plt.title("Decision Tree: Morning Person Classifier", fontsize=12, pad=20)
plt.tight_layout()
plt.show()

# 6. SHOW DECISION RULES
print("🔍 DECISION RULES:")
print("="*40)
print("How the tree makes decisions:\n")

# Get feature importances
importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': tree_model.feature_importances_
}).sort_values('Importance', ascending=False)

print("Most important features:")
print(importance)
print("\n")

# 7. PREDICT NEW PEOPLE WITH COFFEE FOCUS
print("🎯 PREDICTING NEW PEOPLE (Coffee Focus):")
print("="*40)

new_people = [
    # Early bird, low coffee
    {
        'name': 'Early Emma',
        'wake_time': 5.5,   # 5:30 AM
        'energy_morning': 9,
        'energy_evening': 4,
        'coffee_cups': 1
    },
    # Night owl, high coffee
    {
        'name': 'Coffee Carl',
        'wake_time': 9.5,   # 9:30 AM
        'energy_morning': 4,
        'energy_evening': 8,
        'coffee_cups': 5
    },
    # In-between coffee drinker
    {
        'name': 'Moderate Mike',
        'wake_time': 7.2,   # 7:12 AM
        'energy_morning': 6,
        'energy_evening': 5,
        'coffee_cups': 3
    },
    # Morning person with high coffee (rare!)
    {
        'name': 'Caffeine Chloe',
        'wake_time': 6.0,   # 6:00 AM
        'energy_morning': 8,
        'energy_evening': 3,
        'coffee_cups': 4
    }
]

for i, person in enumerate(new_people):
    sample_df = pd.DataFrame([{k: v for k, v in person.items() if k != 'name'}])
    prediction = tree_model.predict(sample_df)[0]
    probability = tree_model.predict_proba(sample_df)[0][prediction]
    
    status = "✅ MORNING PERSON" if prediction == 1 else "🌙 NOT MORNING PERSON"
    coffee_emoji = "☕" * person['coffee_cups']
    
    print(f"\n🧑‍💼 {person['name']}:")
    print(f"  • Wake time: {person['wake_time']:.1f} AM")
    print(f"  • Morning energy: {person['energy_morning']}/10")
    print(f"  • Evening energy: {person['energy_evening']}/10")
    print(f"  • Coffee: {person['coffee_cups']} cups {coffee_emoji}")
    print(f"  📊 Prediction: {status}")
    print(f"  🔍 Confidence: {probability:.1%}")

# 8. COFFEE-SPECIFIC ANALYSIS
print("\n" + "="*50)
print("☕ COFFEE IMPACT ANALYSIS:")
print("="*50)

# Create coffee groups
coffee_groups = {}
for cups in range(0, 6):
    coffee_groups[cups] = df[df['coffee_cups'] == cups]

# Print analysis
print("\nMorning Person Rate by Coffee Consumption:")
print("-"*40)
for cups, group in coffee_groups.items():
    if len(group) > 0:
        morning_rate = group['morning_person'].mean() * 100
        avg_wake = group['wake_time'].mean()
        avg_energy_diff = (group['energy_morning'] - group['energy_evening']).mean()
        
        print(f"\n{cups} cup{'s' if cups != 1 else ''}:")
        print(f"  • Morning people: {morning_rate:.1f}%")
        print(f"  • Avg wake time: {avg_wake:.1f} AM")
        print(f"  • Energy difference: {avg_energy_diff:+.1f}")

# 9. SIMPLE VISUALIZATION OF COFFEE IMPACT
print("\n📊 Simple Coffee Impact Chart:")
fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# Chart 1: Morning person rate by coffee cups
coffee_cups = []
morning_rates = []
for cups in range(0, 6):
    group = df[df['coffee_cups'] == cups]
    if len(group) > 0:
        coffee_cups.append(cups)
        morning_rates.append(group['morning_person'].mean() * 100)

ax1.bar(coffee_cups, morning_rates, color=['green', 'lightgreen', 'yellow', 'orange', 'red', 'darkred'])
ax1.set_xlabel('Coffee Cups per Day')
ax1.set_ylabel('Morning People (%)')
ax1.set_title('Coffee vs Morning Person Rate')
ax1.set_xticks(coffee_cups)
ax1.grid(True, alpha=0.3)

# Chart 2: Feature importance
features = importance['Feature']
importance_vals = importance['Importance']
colors = ['red' if 'coffee' in f.lower() else 'blue' for f in features]
ax2.barh(features, importance_vals, color=colors)
ax2.set_xlabel('Importance Score')
ax2.set_title('Feature Importance')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\n" + "="*50)
print("🎉 Done! We can predict morning people considering coffee habits!")
print("="*50)