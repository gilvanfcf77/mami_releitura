num = irandom_range(1,100)
contador = 0
if(num < 3){
    xp = irandom_range(200,600)
    a = instance_create(xp,0, obj_money)
    a.speed = 5
    a.direction = 270

}
else if(num <5){
    xp = irandom_range(100,700)
    b = instance_create(xp,0, obj_tax)
    b.speed = 5
    b.direction = 270

}
contador+=1

num2 = irandom_range(1,1000)
if(num2 <3){
    xp = irandom_range(100,700)
    b = instance_create(xp,0, obj_heart)
    b.speed = 5
    b.direction = 270
}
    

