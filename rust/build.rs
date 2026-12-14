//! Puts app.ico into the exe, so Explorer and shortcuts show it.
fn main() {
    println!("cargo:rerun-if-changed=app.ico");
    winresource::WindowsResource::new().set_icon("app.ico").compile().expect("embed app.ico");
}
