document.addEventListener('DOMContentLoaded', () => {
    // Quick confirmation logging for client-side interactions
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', () => {
            console.log("Client-side interaction submitted successfully.");
        });
    });
});