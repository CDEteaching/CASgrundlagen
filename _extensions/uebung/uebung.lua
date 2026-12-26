-- {{< uebung name >}} bettet die Übung aus uebungen/<name>.json ein.
-- Der Inhalt steht direkt in der Seite, deshalb läuft die Übung auch ohne Webserver.
-- Andere Formate (PDF): kurzer Hinweis auf die Online-Version.

return {
  ["uebung"] = function(args)
    local name = pandoc.utils.stringify(args[1] or ""):gsub("[^%w%-_]", "")
    local path = pandoc.path.join({ quarto.project.directory or ".", "uebungen", name .. ".json" })
    local file = io.open(path, "r")
    if not file then
      error("Shortcode uebung: Datei nicht gefunden: " .. path)
    end
    local json = file:read("a")
    file:close()

    if not quarto.doc.is_format("html:js") then
      return pandoc.Para({ pandoc.Emph("Interaktive Übung: in der Online-Version dieses e-Learnings verfügbar.") })
    end

    quarto.doc.add_html_dependency({
      name = "uebung",
      version = "1.0.0",
      scripts = { { path = "uebung.js", afterBody = true } },
      stylesheets = { "uebung.css" }
    })
    -- "</" darf in einem <script>-Block nicht vorkommen; "<\/" ist gültiges JSON
    json = json:gsub("</", "<\\/")
    return pandoc.RawBlock("html",
      '<div class="uebung" id="uebung-' .. name .. '">' ..
      '<script type="application/json">' .. json .. '</script>' ..
      '<noscript>Diese Übung braucht JavaScript.</noscript></div>')
  end
}
