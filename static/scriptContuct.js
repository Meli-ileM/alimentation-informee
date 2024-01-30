document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector('form');
    const fullName = document.getElementById("name");
    const email = document.getElementById("email");
    const phone = document.getElementById("phone");
    const message = document.getElementById("msg");

    function validateFields() {
        if (!fullName.value.trim() || !email.value.trim() || !phone.value.trim() || !message.value.trim()) {
            Swal.fire({
                title: "Erreur!",
                text: "Veuillez remplir tous les champs du formulaire.",
                icon: "error"
            });
            return false; // Indique que la validation a echoue
        }
        return true; // Indique que la validation a reussi
    }

    function sendEmail() {
        if (!validateFields()) {
            return; // Arrête l'execution de la fonction si la validation echoue
        }

        const bodyMessage = `Nom Complet: ${fullName.value} \nEmail: ${email.value}\nPhone Number: ${phone.value}\nMessage: ${message.value}`;

        Email.send({
            Host: "smtp.elasticemail.com",
            Username: "nesrine.rekai21@gmail.com",
            Password: "C024356BE0B1DF1CCD9C09D20461590482E6",
            To: 'nesrine.rekai21@gmail.com',
            From: "nesrine.rekai21@gmail.com",
            Subject: "Nouveau message de contact",
            Body: bodyMessage
        }).then(
            message => {
                if (message === "OK") {
                    Swal.fire({
                        title: "Succès!",
                        text: "Le message a ete envoye avec succès!",
                        icon: "success"
                    });
                    form.reset();
                } else {
                    Swal.fire({
                        title: "Erreur!",
                        text: "Une erreur s'est produite lors de l'envoi du message.",
                        icon: "error"
                    });
                }
            }
        );
    }

    form.addEventListener("submit", function (e) {
        e.preventDefault();
        sendEmail();
    });
});