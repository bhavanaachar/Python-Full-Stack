
function changeImage() {

    let img = document.getElementById("photo");

    img.setAttribute("src", "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSf0zKibjMM7lKorUpE-OwhcdUQlipCnMvXkvCVQemnYw&s");

    img.setAttribute("alt", "Bike");

    console.log(img.getAttribute("src"));
}