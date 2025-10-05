a={'color':'green','points':5}
print(f"Original dictionary:{a}")
a['on']=0
a['n']=25
print(f"New dictionary:{a}")

a={}
a['color']='green'
a['points']=5
print(a)

alien_0 = {'color': 'green', 'points': 5}

print("--- Raw Python Output ---")
print(alien_0)

print("\n--- User-Friendly Output ---")
for key, value in alien_0.items():
    print(f"{key}: {value}")

a={'color':'green'}
print(f"The aline is {a['color']}.")
a['color']='yellow'
print(f"The alien is now {a['color']}.") 

#empty dictionary,add,delete,modify
d={}
d['name']='James bond'
d['age']=20
d['favorite number']=65
print(d)

del d['age']
print(d)

d['now age']=21
d['favorite number']=34
print(f"Now after updating {d} ")

#loop through dictionary

user={
    'username': 'Bharath',
    'first':'satu',
    'last':'friend',
}
for key,value in user.items():
    print(f"\nKey:{key}")
    print(f"Value:{value}")
#1
fav_lang={
    'Kannada':'Python',
    'English':'C',
    'Hindi': 'C++',
}
for name in fav_lang.keys():
    print(name.title()) 

#2  sorted()  
fav_lang={
    'Kannada':'Python',
    'English':'C',
    'Hindi': 'C++',
    'Tamil':'java',
}
for name in sorted(fav_lang.keys()):
    print(f"{name.title()},Thank you for taking the poll.")

#3    set()
    favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'C++',
    'phil': 'c',
}

for n in set(favorite_languages.values()):
    print(n.title()) 

#Types of dictionary
app0={'color':'Green','points':5}
app1={'color':'Yellow','points':10}
app2={'color':'Red','points':15}
apps=[app0,app1,app2]
for a in apps:
  print(a)

apps=[]
for apps1 in range(30):
   new_app={'color':'Green','points':5,'speeds':'slow'}
   apps.append(new_app)
for app in apps[:5]:
    print(app)
print(".....")  
print(f"Total number of apps:{len(apps)}") 

pizza={
    'crust':'think',
    'toppings':['mushrooms','extra chesse'],
}   
print(f"You ordered a {pizza['crust']}-crust pizza"
      " with the following toppings:")

for topping in pizza['toppings']:
    print(f"\t{topping}")

#A dictionary in a dictionary
users={
    'SJ':{
        'first':'Shanmuka',
        'last': ' J',
        'location':'Kalkata'

    },
    'KC':{
        'first':'Kumar',
        'last':' Indrappa',
        'location':'Chikkayadachi'
    },
}
for username, user_info in users.items():
    print(f"\nUsername:{username}")
    fullname=f"{user_info['first']}{user_info['last']}"
    location=user_info['location']
    print(f"\tFull name:{fullname.title()}")
    print(f"\tLocation:{location.title()}")    
