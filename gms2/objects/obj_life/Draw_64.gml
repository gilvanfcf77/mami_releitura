draw_sprite_stretched(spr_life,0,700,25, 50, 50);
draw_set_colour(c_white);
//draw_text(100, 45, global.lifes);
draw_text_transformed(755, 40, string_hash_to_newline(global.lifes), 1.5, 1.5, 0);

