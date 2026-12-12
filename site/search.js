const search = document.querySelector("#search");
const cards = Array.from(document.querySelectorAll(".case-card"));
const empty = document.querySelector("#search-empty");

if (cards.length) {
  const entries = cards.map((card) => [card, (card.textContent + " " + card.dataset.terms).toLowerCase()]);
  document.querySelector("#search-wrap").hidden = false;

  function filter() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let matches = 0;
    for (const [card, text] of entries) {
      const visible = words.every((word) => text.includes(word));
      card.hidden = !visible;
      if (visible) matches += 1;
    }
    empty.textContent = matches ? "" : "No cases match your search.";
  }

  search.addEventListener("input", filter);
  filter();
}
