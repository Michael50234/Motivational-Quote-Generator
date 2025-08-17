function deleteQuote(quoteID) {
    fetch('/delete-quote', {
        method: "POST",
        body: JSON.stringify({quoteID: quoteID}),
    }).then((_res) => {
        window.location.href= "/";
    });
}
