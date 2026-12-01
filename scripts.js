const ApostlePreview = document.getElementById("ApostlePreview");

const FavoriteDevo = document.getElementById("FavoriteDevo");

const gridFlag = document.getElementById("gridFlag");

const prophetCard = document.getElementById("prophetCard");

const positioningPractice = document.getElementById("positioningPractice");

const galleryPractice = document.getElementById("galleryPractice");

ApostlePreview.addEventListener("click", () => {
    window.location.href = "web_dev_pages/apostles.html";
    console.log("Clicked Apostles");
});
FavoriteDevo.addEventListener("click", () => {
    window.location.href = "web_dev_pages/favdevo.html";
    console.log("Clicked Devo");
});
gridFlag.addEventListener("click", () => {
    window.location.href = "web_dev_pages/flags.html";
    console.log("Clicked Flags");
});
prophetCard.addEventListener("click", () => {
    window.location.href = "web_dev_pages/oaks.html";
    console.log("Clicked Oaks");
});
positioningPractice.addEventListener("click", () => {
    window.location.href = "web_dev_pages/positioning.html";
    console.log("Clicked Positioning");
});
galleryPractice.addEventListener("click", () => {
    window.location.href = "web_dev_pages/gallery.html";
    console.log("Clicked Gallery");
});