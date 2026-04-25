# # import numpy as np
# # import matplotlib.pyplot as plt
# # import h5py
# # import scipy
# # from PIL import Image
# # from scipy import ndimage

# # def load_dataset():
# #     train_dataset = h5py.File('train_dataset.h5', "r")
# #     train_set_x_orig = np.array(train_dataset["train_dataset"][:])
# #     train_set_y_orig = np.array(train_dataset["labels"][:])

# #     train_dataset = h5py.File('test_dataset.h5',"r")    
# #     test_set_x_orig = np.array(test_dataset["train_dataset"][:])
# #     test_set_y_orig = np.array(test_dataset["labels"][:])

# #     classes = ['Not Face', 'Face']
# #     train_set_y_orig = train_set_x_orig.reshape((1, train_set_y_orig.shape[0]))
# #     test_set_y_orig = train_set_y_orig.reshape((1,test_set_y_orig.shape[0]))

# #     return train_set_x_orig, train_set_y_orig , test_set_x_orig , test_set_x_orig , classes

# # print(train_set_x_orig, train_set_y, test_set_x_orig, test_set_y, classes = load_dataset())
# # print(train_set_x_orig.shape, train_set_y.shape, test_set_x_orig.shape,test_set_y.shape)

# # import numpy as np
# # import matplotlib.pyplot as plt
# # import h5py
# # import scipy
# # from PIL import Image
# # from scipy import ndimage

# # def load_dataset():
# #     # Load training dataset
# #     train_dataset = h5py.File('train_dataset.h5', "r")
# #     train_set_x_orig = np.array(train_dataset["train_dataset.h5"][:])  # Training features
# #     train_set_y_orig = np.array(train_dataset["labels"][:])          # Training labels
    
# #     test_dataset = h5py.File('test_dataset.h5', "r")                
# #     test_set_x_orig = np.array(test_dataset["train_dataset.h5"][:])  
# #     test_set_y_orig = np.array(test_dataset["labels"][:])            
    
# #     classes = ['Not Face', 'Face']
# #     train_set_y_orig = train_set_y_orig.reshape((1, train_set_y_orig.shape[0]))

# #     test_set_y_orig = test_set_y_orig.reshape((1, test_set_y_orig.shape[0]))
    
# #     return train_set_x_orig, train_set_y_orig, test_set_x_orig, test_set_y_orig, classes

# # train_set_x_orig, train_set_y, test_set_x_orig, test_set_y, classes = load_dataset()


# # print("Training features shape:", train_set_x_orig.shape)
# # print("Training labels shape:", train_set_y.shape)
# # print("Test features shape:", test_set_x_orig.shape)
# # print("Test labels shape:", test_set_y.shape)
# # print("Classes:", classes)


# import numpy as np
# import matplotlib.pyplot as plt
# import h5py
# import scipy
# from PIL import Image
# from scipy import ndimage

# def load_dataset():
#     train_dataset = h5py.File('train_dataset.h5', "r")
#     train_set_x_orig = np.array(train_dataset["train_dataset"][:])  # Training features
#     train_set_y_orig = np.array(train_dataset["labels"][:])         # Training labels

#     test_dataset = h5py.File('test_dataset.h5',"r")                 # Fixed: test_dataset, not train_dataset
#     test_set_x_orig = np.array(test_dataset["test_dataset"][:])     # Fixed: "test_dataset", not "train_dataset"
#     test_set_y_orig = np.array(test_dataset["labels"][:])           # Test labels

#     classes = ['Not Face', 'Face']
    

#     train_set_y_orig = train_set_y_orig.reshape((1, train_set_y_orig.shape[0]))
#     test_set_y_orig = test_set_y_orig.reshape((1, test_set_y_orig.shape[0]))

#     return train_set_x_orig, train_set_y_orig, test_set_x_orig, test_set_y_orig, classes

# train_set_x_orig, train_set_y, test_set_x_orig, test_set_y, classes = load_dataset()


# print("Training features shape:", train_set_x_orig.shape)
# print("Training labels shape:", train_set_y.shape)
# print("Test features shape:", test_set_x_orig.shape)
# print("Test labels shape:", test_set_y.shape)
# print("Classes:", classes)


# train_set_x_flatten = train_set_x_orig.reshape(train_set_x_orig.shape[0], -1).T
# test_set_x_flatten = test_set_x_orig.reshape(test_set_x_orig.shape[0], -1).T
# print("train_set_x_flatten shape:" +str(train_set_x_flatten.shape))
# print("train_set_y shape:" + str (train_set_y.shape))
# print("test_set_x_flatten shape:" +str(test_set_x_flatten.shape))
# print("test_set_y shape:" + str (test_set_y.shape))
# print("sanity check after reshapping:" + str(train_set_x_flatten[0:5,0]))


# train_set_x = train_set_x_flatten/255
# test_set_x = test_set_x_flatten/255

# def sigmoid(z):
#     s = 1 / (1 + np.exp(-z))
#     return s
# print("sigmoid([0,2]) = " + str(sigmoid(np.array([0,2]))))


# def initialize_with_zeros(dim):
#     w = np.zeros(shape=(dim,1),dtype=np.float32)
#     b = 0

#     assert(w.shape == (dim,1))
#     assert(isinstance(b, float) or isinstance(b,int))

#     return w, b

# def propagate(w, b, X, Y):
 
#     m = X.shape[1]  

    
#     # FORWARD PROPAGATION (FROM X TO COST)
#     A = sigmoid(np.dot(w.T, X) + b) # Compute activation
#     cost = (-1./m) * np.sum(Y * np.log(A) + (1-Y) * np.log(1-A),axis = 1)  # Compute cost
    
#     # BACKWARD PROPAGATION (TO FIND GRAD)
#     dw = (1./m) * np.dot(X, ((A - Y).T))
#     db = (1./m) * np.sum(A - Y,axis = 1)# Gradient w.r.t bias

#     assert(dw.shape == w.shape)
#     assert(db.dtype == float)
#     cost = np.squeeze((cost))
#     assert(cost.shape ==())
    
#     grads = {"dw": dw,
#              "db": db}
    
#     return grads, cost
# w,b,X,Y = np.array([[1.],[2.]]),2.,np.array([[1.,2.,-1.],[3.,4.,-3.2]]),np.array([[1,0,1]])
# grads, cost = propagate(w,b,X,Y)

# print("dw="+str(grads["dw"]))
# print("db="+str(grads["db"]))
# print("cost="+str(cost))

# def optimize(w,b,X,Y,num_iterations,learning_rate,print_cost):
#     costs = []
#     for i in range(num_iterations):
#         grads, cost = propagate(w=w, b=b, X=X, Y=Y)
#         dw = grads["dw"]
#         db = grads["db"]

#         w = w - learning_rate *dw
#         b = b - learning_rate*db
#         if i % 100 ==0:
#             costs.append(cost)
#         if print_cost and i % 100 ==0:
#             print("Cost after iterations %i: %f"%(i,cost))

#     params = {"w" :w,
#               "b": b}
        
#     grads = {"dw": dw,
#              "db": db}
    
#     return params, grads, costs


# params, grads, costs = optimize(w, b, train_set_x, train_set_y, num_iterations=100,  learning_rate=0.5,print_cost=False)
# print("w = " + str(params["w"]))
# print("b = " + str(params["b"]))
# print("dw = " + str(grads["dw"]))
# print("db = " + str(grads["db"]))

# def predict(w, b, X):
#     m = X.shape[1]
#     Y_prediction = np.zeros((1, m))
#     w = w.reshape(X.shape[0], 1)

#     A = sigmoid(np.dot(w.T, X) + b)

#     for i in range(A.shape[1]):
#         if A[0, i] > 0.5:
#             Y_prediction[0, i] = 1
#         else:
#             Y_prediction[0, i] = 0

#     assert(Y_prediction.shape == (1, m))

#     return Y_prediction





# def model(X_train, Y_train, X_test, Y_test, num_iterations = 2000, learning_rate = 0.5, print_cost = False):
#     w, b = initialize_with_zeros(X_train.shape[0])

#     parameters, grads, costs = optimize(w, b, X_train, Y_train, num_iterations, learning_rate, print_cost)

#     w = parameters["w"]
#     b = parameters["b"]

#     Y_prediction_test = predict(w, b, X_test)
#     Y_prediction_train = predict(w, b, X_train)

#     print("train accuracy: {} %".format(100 - np.mean(np.abs(Y_prediction_train - Y_train)) * 100))
#     print("test accuracy: {} %".format(100 - np.mean(np.abs(Y_prediction_test - Y_test)) * 100))

#     d = {"costs": costs,
#          "Y_prediction_test": Y_prediction_test,
#          "Y_prediction_train": Y_prediction_train,
#          "w": w,
#          "b": b,
#          "learning_rate": learning_rate,
#          "num_iterations": num_iterations}

#     return d


# d = model(train_set_x, train_set_y, test_set_x,test_set_y, num_iterations= 2000, learning_rate= 0.005,print_cost= True)
##############################@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@!!!!!!!!!!!!!!!!!!!!1
import numpy as np
import matplotlib.pyplot as plt
import h5py
import scipy
from PIL import Image
from scipy import ndimage

def load_dataset():
    train_dataset = h5py.File('train_dataset.h5', "r")
    train_set_x_orig = np.array(train_dataset["train_dataset"][:])  # Training features
    train_set_y_orig = np.array(train_dataset["labels"][:])         # Training labels

    test_dataset = h5py.File('test_dataset.h5',"r")                 # Fixed: test_dataset, not train_dataset
    test_set_x_orig = np.array(test_dataset["test_dataset"][:])     # Fixed: "test_dataset", not "train_dataset"
    test_set_y_orig = np.array(test_dataset["labels"][:])           # Test labels

    classes = ['Not Face', 'Face']
    

    train_set_y_orig = train_set_y_orig.reshape((1, train_set_y_orig.shape[0]))
    test_set_y_orig = test_set_y_orig.reshape((1, test_set_y_orig.shape[0]))

    return train_set_x_orig, train_set_y_orig, test_set_x_orig, test_set_y_orig, classes

train_set_x_orig, train_set_y, test_set_x_orig, test_set_y, classes = load_dataset()


print("Training features shape:", train_set_x_orig.shape)
print("Training labels shape:", train_set_y.shape)
print("Test features shape:", test_set_x_orig.shape)
print("Test labels shape:", test_set_y.shape)
print("Classes:", classes)


train_set_x_flatten = train_set_x_orig.reshape(train_set_x_orig.shape[0], -1).T
test_set_x_flatten = test_set_x_orig.reshape(test_set_x_orig.shape[0], -1).T
print("train_set_x_flatten shape:" + str(train_set_x_flatten.shape))
print("train_set_y shape:" + str(train_set_y.shape))
print("test_set_x_flatten shape:" + str(test_set_x_flatten.shape))
print("test_set_y shape:" + str(test_set_y.shape))
print("sanity check after reshaping:" + str(train_set_x_flatten[0:5,0]))


train_set_x = train_set_x_flatten/255
test_set_x = test_set_x_flatten/255

def sigmoid(z):
    s = 1 / (1 + np.exp(-z))
    return s
print("sigmoid([0,2]) = " + str(sigmoid(np.array([0,2]))))


def initialize_with_zeros(dim):
    w = np.zeros(shape=(dim,1), dtype=np.float32)
    b = 0

    assert(w.shape == (dim,1))
    assert(isinstance(b, float) or isinstance(b, int))

    return w, b

def propagate(w, b, X, Y):
    m = X.shape[1]  

    # FORWARD PROPAGATION (FROM X TO COST)
    A = sigmoid(np.dot(w.T, X) + b)  # Compute activation
    
    # FIXED: Removed axis=1 and added epsilon for numerical stability
    cost = (-1./m) * np.sum(Y * np.log(A + 1e-8) + (1-Y) * np.log(1 - A + 1e-8))
    
    # BACKWARD PROPAGATION (TO FIND GRAD)
    # FIXED: Proper gradient calculation
    dZ = A - Y
    dw = (1./m) * np.dot(X, dZ.T)
    db = (1./m) * np.sum(dZ)  # FIXED: Removed axis=1

    assert(dw.shape == w.shape)
    assert(isinstance(db, (float, np.floating)))  # FIXED: Better assertion
    cost = np.squeeze(cost)
    assert(cost.shape == ())
    
    grads = {"dw": dw,
             "db": db}
    
    return grads, cost

# Test the propagate function with small example
print("\n" + "="*60)
print("Testing propagate function with small example...")
w_test, b_test, X_test, Y_test = np.array([[1.],[2.]]), 2., np.array([[1.,2.,-1.],[3.,4.,-3.2]]), np.array([[1,0,1]])
grads, cost = propagate(w_test, b_test, X_test, Y_test)
print("dw=" + str(grads["dw"]))
print("db=" + str(grads["db"]))
print("cost=" + str(cost))
print("="*60 + "\n")

def optimize(w, b, X, Y, num_iterations, learning_rate, print_cost=False):
    costs = []
    
    for i in range(num_iterations):
        grads, cost = propagate(w, b, X, Y)
        dw = grads["dw"]
        db = grads["db"]

        w = w - learning_rate * dw
        b = b - learning_rate * db
        
        if i % 100 == 0:
            costs.append(cost)
            
        if print_cost and i % 100 == 0:
            print(f"Cost after iteration {i}: {cost}")

    params = {"w": w,
              "b": b}
        
    grads = {"dw": dw,
             "db": db}
    
    return params, grads, costs

# Initialize parameters for the actual dataset
print("Initializing parameters for the face detection dataset...")
dim = train_set_x.shape[0]
w, b = initialize_with_zeros(dim)
print(f"Initial w shape: {w.shape}")
print(f"Initial b value: {b}")

# Run optimization with CORRECT parameters
print("\nRunning optimization...")
params, grads, costs = optimize(w, b, train_set_x, train_set_y, 
                                num_iterations=100, 
                                learning_rate=0.5,
                                print_cost=False)

print("\nOptimization results:")
print("w shape = " + str(params["w"].shape))
print("b = " + str(params["b"]))
print("dw shape = " + str(grads["dw"].shape))
print("db = " + str(grads["db"]))

def predict(w, b, X):
    m = X.shape[1]
    Y_prediction = np.zeros((1, m))
    w = w.reshape(X.shape[0], 1)

    A = sigmoid(np.dot(w.T, X) + b)

    for i in range(A.shape[1]):
        if A[0, i] > 0.5:
            Y_prediction[0, i] = 1
        else:
            Y_prediction[0, i] = 0

    assert(Y_prediction.shape == (1, m))

    return Y_prediction

def model(X_train, Y_train, X_test, Y_test, num_iterations=2000, learning_rate=0.5, print_cost=False):
    print("\n" + "="*60)
    print("Starting model training...")
    print(f"Training data shape: {X_train.shape}")
    print(f"Test data shape: {X_test.shape}")
    
    # Initialize parameters
    w, b = initialize_with_zeros(X_train.shape[0])
    
    # Optimize
    parameters, grads, costs = optimize(w, b, X_train, Y_train, 
                                        num_iterations, learning_rate, print_cost)

    w = parameters["w"]
    b = parameters["b"]

    # Predictions
    Y_prediction_test = predict(w, b, X_test)
    Y_prediction_train = predict(w, b, X_train)

    # Calculate accuracies
    train_accuracy = 100 - np.mean(np.abs(Y_prediction_train - Y_train)) * 100
    test_accuracy = 100 - np.mean(np.abs(Y_prediction_test - Y_test)) * 100
    
    print(f"\nTraining accuracy: {train_accuracy:.2f}%")
    print(f"Test accuracy: {test_accuracy:.2f}%")

    d = {"costs": costs,
         "Y_prediction_test": Y_prediction_test,
         "Y_prediction_train": Y_prediction_train,
         "w": w,
         "b": b,
         "learning_rate": learning_rate,
         "num_iterations": num_iterations}
    
    print("="*60)
    return d

# Run the model
print("\n" + "="*60)
print("RUNNING COMPLETE MODEL")
print("="*60)
d = model(train_set_x, train_set_y, test_set_x, test_set_y, 
          num_iterations=2000, 
          learning_rate=0.005,
          print_cost=True)

# Optional: Plot the costs if you want
if d["costs"]:
    plt.figure(figsize=(8, 4))
    plt.plot(d["costs"])
    plt.xlabel('Iterations (per hundreds)')
    plt.ylabel('Cost')
    plt.title(f'Learning rate = {d["learning_rate"]}')
    plt.grid(True)
    plt.show()


# Add this line BEFORE your code to define num_px
num_px = 64  # Assuming 64x64 images based on your dataset

image = "Manahil.jpg"
fname = image

x = np.array(plt.imread(fname))
from PIL import Image
import numpy as np

img = Image.fromarray(x)
img = img.resize((num_px,num_px))
x = np.asarray(img)
x = x.reshape(1,num_px*num_px*3)
x = x.T

# Add this line for normalization (required but missing)
x = x / 255.0

my_predicted_image = predict(d["w"],d["b"], x)

# Fix the typo: plt.imgshow -> plt.imshow
plt.imshow(img)

y = np.squeeze(my_predicted_image)
output = 'Face'
if(y == 0):
    output = 'not a face'
print("y="+str(y)+", your algorithm predicts a \""+output +"\" picture")