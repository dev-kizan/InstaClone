var dark = document.getElementById("clicked");
var white = document.getElementById("white-color");
var lol = document.getElementById("white-2color");

// Function to enable dark mode
function enableDarkMode() {
    document.body.classList.add("dark-mode");
    white.style.filter = "brightness(5)";
    lol.style.filter = "brightness(5)";
    localStorage.setItem("darkMode", "true");
};

// Function to disable dark mode
function disableDarkMode() {
    document.body.classList.remove("dark-mode");
    white.style.filter = "none";
    lol.style.filter = "none";
    localStorage.setItem("darkMode", "false");
};

// Toggle dark mode on button click
dark.onclick = function () {
    if (document.body.classList.contains("dark-mode")) 
        {
        disableDarkMode();
    }   
    else {
    enableDarkMode();
    }
}

// Check if dark mode was previously enabled
if (localStorage.getItem("darkMode") === "true") {
    enableDarkMode();
}


const moreOptionsLink = document.getElementById('more-options');
const popupMenu = document.getElementById('popup-menu');

moreOptionsLink.addEventListener('click', function(event) {
    event.preventDefault();
    const rect = moreOptionsLink.getBoundingClientRect();
    /* Adjusting the popup menu 10px above the 5th link and 10px gap from the navbar */
    popupMenu.style.top = `${rect.top - popupMenu.offsetHeight - 415}px`;
    popupMenu.style.display = popupMenu.style.display === 'none' || popupMenu.style.display === '' ? 'block' : 'none';
});

// CLOSE if click outside
document.addEventListener('click', function(event) {
    if (!popupMenu.contains(event.target) && event.target !== moreOptionsLink) {
        popupMenu.style.display = 'none';
    }
});

// CLOSE if click inside a link in the popup
popupMenu.addEventListener('click', function(event) {
    if (event.target.closest('a')) {
        popupMenu.style.display = 'none';
    }
});

