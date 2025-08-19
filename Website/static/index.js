function deleteQuote(quoteID) {
    fetch("/delete-quote", {
        method: "POST",
        body: JSON.stringify({quoteID: quoteID}),
        })
    .then((_res) => {
        window.location.href= "/";
    });
}

function generateQuote() {
    const quoteElement = document.getElementById("quote");

    fetch("/quote_gen_api")
        .then(res => res.json())
        .then(data => {
            const quoteText = data[0].q;
            const quoteAuthor = data[0].a;
            quoteElement.textContent = `"${quoteText}" — ${quoteAuthor}`;
        })
}

function saveQuote() {
    const quoteElement = document.getElementById("quote");

    fetch("/save_gen_quote", {
        method: "POST",
        body: JSON.stringify(quoteElement.textContent),
        })
}