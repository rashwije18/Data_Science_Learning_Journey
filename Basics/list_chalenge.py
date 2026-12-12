names = ['Josh','Mosh','Alex','Sangakkara','dadasadasdavfbbdgbfbsbssffs','Cox',"ssfgsgfgsgsdgsgs"]

max = names[0]

for item in names:
    if len(item) > len(max):
        max = item

print(max)