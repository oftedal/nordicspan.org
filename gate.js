/* Pre-launch password gate. Not real security: it only keeps casual visitors out.
   Load synchronously in <head> so locked pages never flash their content.
   To change the password, replace H with the SHA-256 hex digest of the new one:
   printf 'new-password' | sha256sum */
(function () {
  var H = "4a82aa9d9c3519e696ca4b21cfce997233caac4e73781d606cbe84a6bffffe40", KEY = "ns-gate";
  try { if (localStorage.getItem(KEY) === H) return; } catch (e) {}
  var html = document.documentElement;
  html.classList.add("locked");

  document.addEventListener("DOMContentLoaded", function () {
    var gate = document.createElement("div");
    gate.className = "gate";
    gate.innerHTML = '<form autocomplete="off"><span class="wordmark"><span class="mark" aria-hidden="true"></span>nordicspan</span>' +
      '<h1>Coming soon.</h1><p>This site is not yet public. Please enter the password to continue.</p>' +
      '<label for="gate-pw">Password</label><div class="row"><input id="gate-pw" type="password" required>' +
      '<button class="button" type="submit">Enter</button></div><p class="error" role="alert"></p></form>';
    document.body.insertBefore(gate, document.body.firstChild);
    var form = gate.querySelector("form"), input = gate.querySelector("input"), err = gate.querySelector(".error");
    input.focus();

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!window.crypto || !crypto.subtle) { err.textContent = "Your browser cannot verify the password."; return; }
      crypto.subtle.digest("SHA-256", new TextEncoder().encode(input.value)).then(function (buf) {
        var h = Array.from(new Uint8Array(buf)).map(function (x) { return x.toString(16).padStart(2, "0"); }).join("");
        if (h === H) {
          try { localStorage.setItem(KEY, H); } catch (e) {}
          html.classList.remove("locked");
          gate.remove();
          window.scrollTo(0, 0);
        } else {
          err.textContent = "Incorrect password. Please try again.";
          input.select();
        }
      });
    });
  });
})();
