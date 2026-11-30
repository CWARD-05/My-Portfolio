const ApostlePreview = document.getElementById("ApostlePreview");

const FavoriteDevo = document.getElementById('FavoriteDevo');

const gridFlag = document.getElementById('gridFlag');

const prophetCard = document.getElementById('prophetCard');

const positioningPractice = document.getElementById('positioningPractice');

const galleryPractice = document.getElementById('galleryPractice');

ApostlePreview.addEventListener("click", () => {
    window.location.href = "web_dev_pages/apostles.html";
});
FavoriteDevo.addEventListener("click", () => {
    window.location.href = "web_dev_pages/favdevo.html";
});
gridFlag.addEventListener("click", () => {
    window.location.href = "web_dev_pages/flags.html";
});
prophetCard.addEventListener("click", () => {
    window.location.href = "web_dev_pages/oaks.html";
});
positioningPractice.addEventListener("click", () => {
    window.location.href = "web_dev_pages/positioning.html";
});
galleryPractice.addEventListener("click", () => {
    window.location.href = "web_dev_pages/gallery.html";
});