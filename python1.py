import random
print("You probaby also never want to learn or do something" \
" so you procrastionated this games will randomly selected " \
"wether you should learn or leave it but dont you dare pretend " \
"that because the second time said not to do it so I will make sure you cant do that ")
doornottodo=["You shuld learn, or do what ever you were planing to do","You can rest for now"]
random_index=random.randint (0,len(doornottodo)-1)
random_fragen=doornottodo [random_index]
print(random_fragen)
input("\nPress Enter to exit...")
