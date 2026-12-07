const fileInput = document.querySelector('input[type="file"]');

if (fileInput) {
    fileInput.addEventListener('change', function () {
        const file = this.files[0];

        if (file && !file.name.toLowerCase().endsWith('.csv')) {
            alert('Please upload a CSV file only!');
            this.value = '';
        }
        else if (file) {
            alert('File selected successfully: ' + file.name);
        }
    });
}

const form = document.querySelector('form');

if (form) {
    form.addEventListener('submit', function (event) {
        if (!fileInput.files.length) {
            event.preventDefault();
            alert('Please select a CSV file!');
        }
    });
}
