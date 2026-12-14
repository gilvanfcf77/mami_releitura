//Get player input
key_left = keyboard_check(vk_left);
key_right = keyboard_check(vk_right);
key_jump = keyboard_check_pressed(vk_space);
key_down = keyboard_check(vk_down);
key_up = keyboard_check(vk_up);
gohome = keyboard_check(vk_home);
gamepause = keyboard_check(vk_escape);

//Calculate movement

var move = key_right - key_left;
hsp = move * walksp;
vsp = vsp + grv;

if(place_meeting(x, y+1, obj_wall)) && (key_jump){

    vsp = -10;
    audio_play_sound(snd_jump, 1, false);
    
}

//Horizontal Colision
if(place_meeting(x+hsp, y, obj_wall)){

    while(!place_meeting(x+sign(hsp), y, obj_wall)){
        x = x + sign(hsp);
    }
    hsp = 0;
}
x = x + hsp;

//Vertical Colision
if(place_meeting(x, y+vsp, obj_wall)){

    while(!place_meeting(x, y+sign(vsp), obj_wall)){
        y = y + sign(vsp);
    }
    vsp = 0;
}
y = y + vsp

if (global.lifes <= 0)
{
    audio_stop_sound(mus_game);
    audio_play_sound(snd_gameover, 1, false);
    room_goto(Over)
}
    

///Animacoes

image_speed = 0.3;


if(move!=0){
    image_xscale = sign(move);
}


if(place_meeting(x,y+1,obj_wall)) {
    if (move != 0){
        sprite_index = spr_walk;  
    } 
    else{
        sprite_index = spr_idle;

}

} 

else if(vsp <= 0) {
    sprite_index = spr_jump;
} 
else{
    sprite_index = spr_land;
}

