# 1st class
# python --version
# python -m pip --version
# import this


# object reference or address

# x=5
# print(id(x))
# y=5
# print(id(y))

# value error
# no="15.5"
# print(int(no))

# Correct order
# no="15.5"
# print(int(float(no)))

# a,b,c=10,20,30
# a=b=c=30

# swap the content oftwo variable without temp var
# x=10
# y=15
# x,y=y,x
# print("x: ",x,"y:",y)

# floor division
# x=3
# y=2
# print(x//y) 
# ans is 1

# exponential operator
# x=3
# y=3
# print(x ** y)

# print("lahari ",end="")
# print(" kotyan",end="")
# print(" engineer")

# x=5
# y=2
# print(f"the sum of {x} and {y} is {x+y}")

# x=10
# y=0
# print(x<<y)

# 32 16 8 4 2 1
#       1 0 1 0 -->10
# 1  0  1 0 0 0 -->2 shift (left shift)
#       0 0 1 0 | 1 0 X-->2  (right shift)

# 1 1 1 1 (bitiwise or)
# 0 0 1 0(bitwise and)
# 1 1 0 1 (biwise xor)

# sameno ^ sameno ->=0
# anyno ^ 0      ->=sameno

# print(x^y)
# print(x^0)

# name="abcdfe"
# if "abc" in name:
#     print("present")
# else:
#     print("absent")


# while loop
# i=0
# x=10
# while i<=6:
#     i+=1
#     x+=3
#     if x>16:
#         x+=1
#         continue
# else:
#     print("fallback statement")
# print(x)

# for loop
# for i in range(1,11,2):
#     print(i)

# for i in range(6):
#     print(i)

# for i in range(6,-1,-1):
#     print(i)

# collections
# 1. list
# 2. tuple
# 3. dictionary
# 4. set


# list has positive index and also negative index

# data=[1,2,3,4,5]

# data.append(6)
# print(data)
# data.insert(0,0)
# print(data)
# data[-1]=100
# print(data)
# data[0]=100
# print(data)

# removal of an element

# data.pop()
# print(data)

# data.pop(0)
# print(data)

# data.remove(3)
# print(data)
# i=0
# for v in data:
#     print(v,i)
#     i+=1

# concatenation of the list
# list1=[10,20,30]
# list2=[40,50]
# print(list1+list2)
# print(list1-list2)->not possible
# print(set(list1)-set(list2))

# data=[2,1,3,5,0]
# data.sort()
# print(data)

# data=[2,1,3,5,0]
# data.sort(reverse=True)
# print(data)

# list coprehension
# data=[n for n in range(1,21) if n%2==0]
# print(data)

# name="abcdefghij"
# create a list to have all not vowels from list
# data=[ch for ch in name if ch not in 'aeiou']
# print(data)

# tuple
# data=(3.14,)
# print(type(data))

# set
# data={8,2,1,2,3,1,4,5}
# print(data)

# data.add(7)
# print(data)
# data.remove(7)
# print(data)

# for v in data:
#     print(v ,end=" ")

# a={10,20,30}
# b={30,40,50}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))

# dictionary
# duplicate keys are not allowed
# if we pass dupliate key and value latest key and value will be get generated

# data={
#     "name":"lahari",
#     "usn":"123"
# }

# add
# data['college']='NSB'

# update
# data['college']='SCEM'
# print(data)

# access
# print(data['name'])

# list of dictinaries

# data=[
#     {"name":"A","age":21},
#     {"name":"b","age":22},
#     {"name":"c","age":23}
# ]

# for i in data:
#     print(i['name'])

# data={
#     "type":"ecommerce",
#     "warehouse_data":[
#         {"product":"A","qty":15},
#          {"product":"A","qty":20},
#           {"product":"A","qty":5},
#     ]
# }

# sum=0
# for d in data['warehouse_data']:
#     sum+=d['qty']
# print(sum)

# data={
#     "type":"ecomerce",
#     "warehouse_data":[
#         {
#             "category":"smart phones",
#             "products":[
#                 {"products":"iphone","ratings":[4.5,4.9]},
#                 {"products":"nothing","ratings":[3.9,4.2]},
#                 {"products":"samsung","ratings":[4.1,4.7]}
#             ]
#         },
#         {
#             "category":"laptops",
#             "products":[
#                 {"products":"macbook","ratings":[4.5,4.9]},
#                 {"products": "dell","ratings":[3.9,4.2]},
#                 {"products":"hp","ratings":[4.1,4.7]}
#             ]
#         }
#     ]
# }

# print(data)

# for d in data['warehouse_data']:
#     total_rating=0
#     no_ratings=0
#     for p in d['products']:
#         for r in p['ratings']:
#             total_rating+=r
#             no_ratings+=1
#     print(f"category: {d['category']} | Avg Ratings: {total_rating/no_ratings}")

# def returnMultipleValues():
#     x=10.5
#     y=10
#     z='A'
#     return x,y,z
# print(type(returnMultipleValues()))
# a,b,c=returnMultipleValues()

# Arbitary Functions
# def arb(*args):
#     print(args) #Tuple
# arb(10,20,30,50.5,'A')

# def arb(**kwargs):
#     print(kwargs) #Dictionary
# arb(name='Lahari',age=19) 

# lambda function(anonymous function)
# area_of_circle=lambda pie,r:pie*(r**2)
# print(area_of_circle(3.14,10))

# Second class

# Exception handling

# print("before exception")
# # x=10
# # y=0
# try:
#     # z=x/y
#     # print(z)
#     x=10
#     print("text"+x)
# except ZeroDivisionError as zd:
#     print(f"zero division error")
# except Exception as e:
#     print(f"logged this exception {e}")
# print("after exception")

# Machine learning (ML) is a way to train software, called a model, to make predictions or generate content using data.
# two componenents of model
#  alogorithm and storage(data)

# chatgpt is general purpose LLM
# A general-purpose model (GPAI or foundation model) is an artificial intelligence system trained on vast, broad data that can competently perform many distinct, unprescribed tasks. Examples include text generators, image creators, and multimodal systems.
# prediction 
# classification ->yes or no (sentimental annalysis)
# grouping realted problem

# Supervised learning is a type of machine learning where an algorithm trains on labeled data—consisting of input features and correct output labels—to learn how to map inputs to outputs and predict results for new, unseen data. Its two main problem types are classification and regression
# Unsupervised learning is a machine learning technique where models analyze unlabeled data to discover hidden structures, patterns, or groupings on their own. Key approaches include clustering, association rule learning, and dimensionality reduction.

#A black box is a system where you can see the input and output, but you don't know how the system makes its decisions internally.
#Artificial General Intelligence (AGI) is a type of artificial intelligence that can understand, learn, and perform any intellectual task that a human can do.