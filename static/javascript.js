function validateForm(event) {
  
    const username = document.querySelector('input[name="username"]').value;
    const dns = document.querySelector('input[name="dns"]').value;
    const ip = document.querySelector('input[name="ip"]').value;
    
    if (username === "" || dns === "" || ip === "") {
  
        event.preventDefault();
  
        alert("All fields must be filled out!");
        
        if (username === "") {
            document.querySelector('input[name="username"]').style.borderColor = "red";
        }
        if (dns === "") {
            document.querySelector('input[name="dns"]').style.borderColor = "red";
        }
        if (ip === "") {
            document.querySelector('input[name="ip"]').style.borderColor = "red";
        }
        
        return false;
    }
    return true;
}


document.addEventListener('DOMContentLoaded', function () {
    const form = document.querySelector('form');
    form.addEventListener('submit', validateForm);
});

