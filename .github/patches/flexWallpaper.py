import shutil

PATH = "src/platform/windows.rs"
src = open(PATH, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in src else "\n"
src = src.replace("\r\n", "\n")

def swap(old, new):
    global src
    assert src.count(old) == 1, "RustDesk changed, patch needs update: " + old
    src = src.replace(old, new)

swap('''        if !Self::need_remove() {
            bail!("already solid color");
        }
        let old_path = match Self::get_recent_wallpaper() {''',
'''        let solid = !Self::need_remove();
        let old_path = match Self::get_recent_wallpaper() {
            _ if solid => String::new(),''')

swap('''        Self::set_wallpaper(None)?;
''', '''        // Public folder: readable by the user even when written by SYSTEM
        let dir = std::env::var("PUBLIC").unwrap_or_else(|_| "C:\\\\Users\\\\Public".to_owned());
        let image = format!("{}\\\\{}-wallpaper.png", dir, crate::get_app_name());
        if let Err(e) = std::fs::write(&image, include_bytes!("wallpaper.png")) {
            log::warn!("Failed to write wallpaper: {:?}", e);
        }
        Self::set_wallpaper(Some(image))?;
''')

open(PATH, "w", encoding="utf-8", newline="").write(src.replace("\n", nl))
shutil.copy("wallpaper.png", "src/platform/wallpaper.png")
print("Custom wallpaper patch applied")
