let image_jeu = document.querySelector("#img_main");
// https://www.w3schools.com/JS//js_random.asp
let rand = Math.floor(Math.random() * 9);

if (rand === 1) {
	image_jeu.src="Photos/Image_du_jeu.png";
}
else if (rand === 2) {
	image_jeu.src="Photos/Image_du_jeu_1.png";
}
else if (rand === 3) {
	image_jeu.src="Photos/Image_du_jeu_2.png";
}
else if (rand === 4) {
	image_jeu.src="Photos/Image_du_jeu_3.png";
}
else if (rand === 5) {
	image_jeu.src="Photos/Image_du_jeu_4.png";
}
else if (rand === 6) {
	image_jeu.src="Photos/Image_du_jeu_5.png";
}
else if (rand === 7) {
	image_jeu.src="Photos/Image_du_jeu_6.png";
}
else if (rand === 8) {
	image_jeu.src="Photos/Image_du_jeu_7.png";
}