// FutureFoodWorld – Newsletter-Anmeldung
// Schickt E-Mail, Sprache und Einwilligung an den Anmeldedienst (Cloudflare Worker),
// der den Kontakt per Maileon-API mit Double-Opt-in anlegt.
//
// Adresse des Anmeldedienstes (Cloudflare Worker "ffw-signup"):
var SIGNUP_ENDPOINT = "https://ffw-signup.a-loeffel.workers.dev";

(function () {
  var form = document.getElementById("signup");
  if (!form) return;
  var msg = form.querySelector(".msg");
  var button = form.querySelector("button");

  function show(text, isError) {
    msg.textContent = text;
    msg.classList.toggle("error", !!isError);
    msg.hidden = false;
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;

    if (!SIGNUP_ENDPOINT) {
      show(form.dataset.pending, false);
      return;
    }

    form.classList.add("sending");
    button.disabled = true;

    fetch(SIGNUP_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: form.email.value,
        lang: form.dataset.lang,
        consent: form.consent.checked,
        website: form.website.value
      })
    })
      .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
      .then(function (res) {
        if (res && res.ok) {
          show(form.dataset.ok, false);
          form.reset();
        } else {
          show(form.dataset.err, true);
        }
      })
      .catch(function () { show(form.dataset.err, true); })
      .then(function () {
        form.classList.remove("sending");
        button.disabled = false;
      });
  });
})();
