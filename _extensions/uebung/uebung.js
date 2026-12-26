// Interaktive Übungen des e-Learnings. Inhalte: uebungen/*.json, Beschreibung: uebungen/README.md.
// Es wird nichts gespeichert und nichts übertragen.
(function () {
  // Kleiner Helfer: Element mit Klasse und (vertrauenswürdigem) HTML aus den JSON-Dateien
  function el(tag, cls, html) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (html !== undefined) node.innerHTML = html;
    return node;
  }
  function button(label, cls, onClick) {
    var b = el('button', 'ue-btn ' + (cls || ''), label);
    b.type = 'button';
    b.addEventListener('click', onClick);
    return b;
  }

  var uid = 0;

  var typen = {
    zeitleiste: function (root, d) {
      var legende = el('div', 'ue-legende');
      Object.keys(d.spuren).forEach(function (s) {
        legende.appendChild(el('span', 'ue-spur-' + s, d.spuren[s]));
      });
      root.appendChild(legende);
      var liste = el('ol', 'ue-zeitleiste');
      d.stationen.forEach(function (s) {
        var li = el('li', 'ue-spur-' + s.spur);
        li.appendChild(el('span', 'ue-jahr', s.jahr));
        li.appendChild(el('strong', '', s.titel));
        li.appendChild(el('span', 'visually-hidden', ' (' + d.spuren[s.spur] + ')'));
        li.appendChild(el('p', '', s.text));
        liste.appendChild(li);
      });
      root.appendChild(liste);
      root.appendChild(el('p', 'ue-hinweis', '<strong>Zum Nachdenken:</strong> ' + d.frage));
    },

    sortieren: function (root, d) {
      d.runden.forEach(function (runde) {
        var box = el('div', 'ue-runde');
        if (runde.titel) box.appendChild(el('p', 'ue-rundentitel', runde.titel));
        root.appendChild(box);

        var karten = runde.karten.map(function (k) {
          var feld = el('fieldset', 'ue-karte');
          feld.appendChild(el('legend', '', k.text));
          var name = 'ue-' + (uid++);
          var wahl = el('div', 'ue-zonen');
          runde.zonen.forEach(function (z, i) {
            var label = el('label');
            var input = el('input');
            input.type = 'radio';
            input.name = name;
            input.value = i;
            label.appendChild(input);
            label.appendChild(el('span', '', z));
            wahl.appendChild(label);
          });
          feld.appendChild(wahl);
          var feedback = el('p', 'ue-feedback');
          feedback.hidden = true;
          feld.appendChild(feedback);
          // Wer die Wahl ändert, prüft neu
          feld.addEventListener('change', function () { zuruecksetzen(karte); });
          box.appendChild(feld);
          var karte = { daten: k, feld: feld, feedback: feedback };
          return karte;
        });

        var status = el('p', 'ue-status');
        status.setAttribute('role', 'status');
        var leiste = el('div', 'ue-leiste');
        leiste.appendChild(button('Überprüfen', 'ue-haupt', function () { auswerten(false); }));
        leiste.appendChild(button('Lösung anzeigen', '', function () { auswerten(true); }));
        leiste.appendChild(button('Neu beginnen', '', function () {
          karten.forEach(function (k) {
            k.feld.querySelectorAll('input').forEach(function (i) { i.checked = false; });
            zuruecksetzen(k);
          });
          status.textContent = '';
        }));
        box.appendChild(leiste);
        box.appendChild(status);

        function zuruecksetzen(k) {
          k.feld.classList.remove('ue-richtig', 'ue-falsch');
          k.feedback.hidden = true;
        }

        function auswerten(loesen) {
          var richtig = 0, offen = 0;
          karten.forEach(function (k) {
            zuruecksetzen(k);
            if (loesen) k.feld.querySelector('input[value="' + k.daten.richtig[0] + '"]').checked = true;
            var wahl = k.feld.querySelector('input:checked');
            if (!wahl) { offen++; return; }
            var ok = k.daten.richtig.indexOf(Number(wahl.value)) >= 0;
            if (ok) richtig++;
            k.feld.classList.add(ok ? 'ue-richtig' : 'ue-falsch');
            k.feedback.innerHTML = ok
              ? '<strong>' + (loesen ? 'Lösung' : 'Passt') + ':</strong> ' + k.daten.feedback
              : '<strong>Schauen Sie nochmals hin.</strong>';
            k.feedback.hidden = false;
          });
          status.innerHTML = (loesen ? '' : richtig + ' von ' + karten.length + ' passend zugeordnet' +
            (offen ? ', ' + offen + ' noch offen' : '') + '. ') + d.hinweis;
        }
      });
    },

    karten: function (root, d) {
      root.appendChild(el('p', '', d.einleitung));
      var i = 0, offen = false;
      var karte = el('div', 'ue-dialog');
      karte.setAttribute('aria-live', 'polite');
      var leiste = el('div', 'ue-leiste');
      var zurueck = button('Zurück', '', function () { i--; offen = false; zeigen(); });
      var drehen = button('', 'ue-haupt', function () { offen = !offen; zeigen(); });
      var weiter = button('Weiter', '', function () { i++; offen = false; zeigen(); });
      [zurueck, drehen, weiter].forEach(function (b) { leiste.appendChild(b); });
      var ende = el('p', 'ue-hinweis', d.abschluss);
      [karte, leiste, ende].forEach(function (n) { root.appendChild(n); });
      function zeigen() {
        var k = d.karten[i], letzte = i === d.karten.length - 1;
        karte.classList.toggle('ue-offen', offen);
        karte.innerHTML = '';
        karte.appendChild(el('span', 'ue-schritt', 'Karte ' + (i + 1) + ' von ' + d.karten.length +
          (offen ? ', Rückseite' : '')));
        karte.appendChild(el('p', '', offen ? k.hinten : k.vorne));
        drehen.textContent = offen ? 'Zurückdrehen' : 'Karte umdrehen';
        zurueck.disabled = i === 0;
        weiter.disabled = letzte;
        ende.hidden = !(letzte && offen);
      }
      zeigen();
    },

    szenario: function (root, d) {
      var pfad = ['start'], gesehen = {};
      var alleEnden = {};
      Object.keys(d.knoten).forEach(function (k) { if (d.knoten[k].ende) alleEnden[d.knoten[k].ende] = true; });
      var buehne = el('div', 'ue-buehne');
      root.appendChild(buehne);

      function gehe(neu) { pfad = neu; zeigen(true); }

      function zeigen(fokus) {
        var k = d.knoten[pfad[pfad.length - 1]];
        buehne.innerHTML = '';
        var titel = el('p', 'ue-rundentitel', k.ende ? 'Ende: ' + k.ende : k.titel);
        titel.tabIndex = -1;
        buehne.appendChild(el('span', 'ue-schritt', k.ende ? 'Ihr Ergebnis' : 'Entscheidung ' + pfad.length + ' von 2'));
        buehne.appendChild(titel);
        buehne.appendChild(el('div', '', k.text));

        var leiste = el('div', 'ue-leiste');
        if (k.ende) {
          gesehen[k.ende] = true;
          buehne.appendChild(el('p', '', '<strong>Frage an Sie:</strong> ' + k.frage));
          buehne.appendChild(el('p', 'ue-rundentitel', 'Systemprofil: ' + k.bewegt.length + ' von ' +
            d.bedingungen.length + ' Bedingungen bewegt'));
          var profil = el('ul', 'ue-profil');
          d.bedingungen.forEach(function (b, i) {
            var an = k.bewegt.indexOf(i) >= 0;
            profil.appendChild(el('li', an ? 'ue-bewegt' : '', '<small>' + b.ebene + '</small><strong>' + b.name +
              '</strong><span>' + (an ? '● bewegt' : '○ unberührt') + '</span>'));
          });
          buehne.appendChild(profil);
          buehne.appendChild(el('p', 'ue-hinweis', d.abschluss));
          buehne.appendChild(el('p', '', 'Sie haben ' + Object.keys(gesehen).length + ' von ' +
            Object.keys(alleEnden).length + ' möglichen Enden gesehen.'));
          leiste.appendChild(button('Nochmals spielen', 'ue-haupt', function () { gehe(['start']); }));
        } else {
          buehne.appendChild(el('p', 'ue-frage', k.frage));
          var wahl = el('div', 'ue-optionen');
          k.optionen.forEach(function (o) {
            wahl.appendChild(button(o.text, 'ue-option', function () { gehe(pfad.concat(o.ziel)); }));
          });
          buehne.appendChild(wahl);
        }
        if (pfad.length > 1) {
          leiste.appendChild(button('Letzte Entscheidung ändern', '', function () { gehe(pfad.slice(0, -1)); }));
        }
        buehne.appendChild(leiste);
        if (fokus) {
          titel.focus({ preventScroll: true });
          root.scrollIntoView({ block: 'start' });
        }
      }
      zeigen(false);
    }
  };

  document.querySelectorAll('.uebung').forEach(function (root) {
    var d = JSON.parse(root.querySelector('script[type="application/json"]').textContent);
    root.setAttribute('role', 'group');
    root.setAttribute('aria-label', 'Übung: ' + d.titel);
    root.appendChild(el('p', 'ue-titel', d.titel));
    typen[d.typ](root, d);
  });
})();
