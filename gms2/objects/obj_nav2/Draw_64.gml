/// @description Texto "Press space" piscando

var texto = "PRESS SPACE TO RETURN HOME";
var tx = 500; // deslocado para a direita para não cobrir o personagem
var ty = 410;
var escala = 2;

// Pulsa entre quase invisível e totalmente visível (ciclo de ~2,5 s)
var alfa = 0.5 + 0.5 * sin(current_time / 400);

draw_set_halign(fa_center);
draw_set_valign(fa_middle);

// Contorno escuro para destacar sobre o fundo
draw_set_alpha(alfa);
draw_set_colour(c_black);
for (var dx = -2; dx <= 2; dx += 2) {
    for (var dy = -2; dy <= 2; dy += 2) {
        if (dx != 0 || dy != 0) {
            draw_text_transformed(tx + dx, ty + dy, texto, escala, escala, 0);
        }
    }
}

// Texto principal
draw_set_colour(c_white);
draw_text_transformed(tx, ty, texto, escala, escala, 0);

// Restaura o estado de desenho
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
