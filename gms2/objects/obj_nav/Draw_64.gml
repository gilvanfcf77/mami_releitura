/// @description Aviso piscando + instruções de controle

// Texto branco com contorno preto (centralizado no ponto dado)
var texto_contorno = function(_x, _y, _texto, _escala) {
    draw_set_colour(c_black);
    for (var dx = -2; dx <= 2; dx += 2) {
        for (var dy = -2; dy <= 2; dy += 2) {
            if (dx != 0 || dy != 0) {
                draw_text_transformed(_x + dx, _y + dy, _texto, _escala, _escala, 0);
            }
        }
    }
    draw_set_colour(c_white);
    draw_text_transformed(_x, _y, _texto, _escala, _escala, 0);
};

// Tecla: retângulo preto arredondado com borda branca
var tecla = function(_x1, _y1, _x2, _y2) {
    draw_set_colour(c_black);
    draw_roundrect_ext(_x1, _y1, _x2, _y2, 8, 8, false);
    draw_set_colour(c_white);
    draw_roundrect_ext(_x1, _y1, _x2, _y2, 8, 8, true);
};

draw_set_halign(fa_center);
draw_set_valign(fa_middle);

// ---------- "PRESS SPACE TO START" pulsando (ciclo de ~2,5 s) ----------
draw_set_alpha(0.5 + 0.5 * sin(current_time / 400));
texto_contorno(display_get_gui_width() / 2, 40, "PRESS SPACE TO START", 2);
draw_set_alpha(1);

// ---------- Instruções (lado esquerdo da tela) ----------
var cx = 110;   // centro da coluna de instruções
var lado = 30;  // tamanho de cada tecla
var vao = 6;    // espaço entre as teclas

// Setas esquerda / direita
var ty1 = 110;
var ty2 = ty1 + lado;
var esq_x1 = cx - vao / 2 - lado;
var dir_x1 = cx + vao / 2;
tecla(esq_x1, ty1, esq_x1 + lado, ty2);
tecla(dir_x1, ty1, dir_x1 + lado, ty2);

// Triângulos das setas
var meio_y = (ty1 + ty2) / 2;
var m = 8;  // metade da altura do triângulo
draw_set_colour(c_white);
var ex = esq_x1 + lado / 2;
draw_triangle(ex - 5, meio_y, ex + 5, meio_y - m, ex + 5, meio_y + m, false);
var dxm = dir_x1 + lado / 2;
draw_triangle(dxm + 5, meio_y, dxm - 5, meio_y - m, dxm - 5, meio_y + m, false);

texto_contorno(cx, ty2 + 16, "MOVE", 1.2);

// Barra de espaço
var bw = 120;
var by1 = 180;
var by2 = by1 + lado;
tecla(cx - bw / 2, by1, cx + bw / 2, by2);
draw_set_colour(c_white);
draw_text_transformed(cx, (by1 + by2) / 2, "SPACE", 1, 1, 0);

texto_contorno(cx, by2 + 16, "JUMP", 1.2);

// Restaura o estado de desenho
draw_set_colour(c_white);
draw_set_alpha(1);
draw_set_halign(fa_left);
draw_set_valign(fa_top);
