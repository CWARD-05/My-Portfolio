const HeaderLogo = document.getElementById('header_logo')

const linkedinLink = document.getElementById('linkedin')

const instagramLink = document.getElementById('instagram')

const facebookLink = document.getElementById('facebook')

const youtubeLink = document.getElementById('youtube')

const emailLink = document.getElementById('email')

const aboutBtn = document.getElementById('about_btn')

const ApostlePreview = document.getElementById("ApostlePreview");

const FavoriteDevo = document.getElementById("FavoriteDevo");

const gridFlag = document.getElementById("gridFlag");

const prophetCard = document.getElementById("prophetCard");

const positioningPractice = document.getElementById("positioningPractice");

const galleryPractice = document.getElementById("galleryPractice");

HeaderLogo.addEventListener("click", () => {
    window.location.href = "index.html";
    console.log("Clicked IMG");
});

linkedinLink.addEventListener("click", () => {
    window.location.href = "https://www.linkedin.com/";
    console.log("Clicked IMG");
});
instagramLink.addEventListener("click", () => {
    window.location.href = "https://www.instagram.com/";
    console.log("Clicked IMG");
});
facebookLink.addEventListener("click", () => {
    window.location.href = "https://www.facebook.com/";
    console.log("Clicked IMG");
});
youtubeLink.addEventListener("click", () => {
    window.location.href = "https://www.youtube.com/";
    console.log("Clicked IMG");
});
emailLink.addEventListener("click", () => {
    window.location.href = "https://www.gmail.com/";
    console.log("Clicked IMG");
});
if (aboutBtn) {
    aboutBtn.addEventListener("click", () => {
        window.location.href = "about_me.html";
        console.log("Clicked IMG");
    });
}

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