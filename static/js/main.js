
// Fetch and display trending movies using Tailwind CSS
async function getTranding() {
    const response = await fetch("/movies/trending");
    const data = await response.json();
    const movies = data.results || [];
    const movieContainer = document.getElementById("trendingMovies");

    // Clear previous content
    while (movieContainer.firstChild) {
        movieContainer.removeChild(movieContainer.firstChild);
    }

    movies.forEach(movie => {
        // Card container
        const card = document.createElement("div");
        card.className = "w-full sm:w-1/2 md:w-1/3 lg:w-1/4 p-2";

        // Card inner
        const cardInner = document.createElement("div");
        cardInner.className = "bg-white rounded-lg shadow-lg overflow-hidden flex flex-col h-full transition-transform hover:-translate-y-1 duration-300";

        // Image
        const img = document.createElement("img");
        img.src = `https://image.tmdb.org/t/p/w500${movie.poster_path}`;
        img.alt = movie.title || movie.name;
        img.className = "w-full h-64 object-cover mb-2";

        // Title
        const title = document.createElement("h5");
        title.textContent = movie.title || movie.name;
        title.className = "text-lg font-bold text-center mt-2";

        // Overview
        const overview = document.createElement("p");
        overview.textContent = movie.overview;
        overview.className = "text-gray-600 text-sm px-2 mb-2";

        // Assemble card
        cardInner.appendChild(img);
        cardInner.appendChild(title);
        cardInner.appendChild(overview);
        card.appendChild(cardInner);
        movieContainer.appendChild(card);
    });

    console.log(data);
}

window.onload = () => {
    getTranding();
};