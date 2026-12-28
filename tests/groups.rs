//! Every folder `<kind>/<name>` is one group: its files, what its `resource.json` says and its licence's
//! text. kition-base's tools/publish-resources.mjs makes an npm package of each.

use std::path::{Path, PathBuf};

use serde_json::Value;

/// The kinds of files here, each with the endings its files have and the licences they may have.
const KINDS: [(&str, &[&str], &[&str]); 2] = [("fonts", &["ttf", "otf"], &["OFL-1.1", "Apache-2.0", "MIT"]), ("instruments", &["opus", "json"], &["CC0-1.0"])];

fn entries(folder: &Path) -> Vec<PathBuf> {
    let mut entries: Vec<PathBuf> = std::fs::read_dir(folder).unwrap().map(|entry| entry.unwrap().path()).collect();
    entries.sort();
    entries
}

#[test]
fn every_group_has_its_files_its_licence_and_says_whose_it_is() {
    let root = Path::new(env!("CARGO_MANIFEST_DIR"));
    let mut groups = 0;
    for (kind, endings, licences) in KINDS {
        for group in entries(&root.join(kind)).into_iter().filter(|entry| entry.is_dir()) {
            let name = format!("{kind}/{}", group.file_name().unwrap().to_string_lossy());
            let said = std::fs::read_to_string(group.join("resource.json")).unwrap_or_else(|error| panic!("{name}/resource.json: {error}"));
            let said: Value = serde_json::from_str(&said).unwrap_or_else(|error| panic!("{name}/resource.json: {error}"));
            for member in ["version", "title", "authors", "source"] {
                assert!(said[member].as_str().is_some_and(|text| !text.trim().is_empty()), "{name} has no {member}");
            }
            assert!(said["source"].as_str().unwrap().starts_with("https://"), "{name}");
            assert!(licences.contains(&said["license"]["id"].as_str().unwrap()), "{name}: {}", said["license"]);
            let text = said["license"]["text"].as_str().unwrap();
            let named = [text, text.trim_end_matches(".txt")];
            assert!(named.iter().any(|text| group.join(text).is_file()), "{name} has no {text}");
            let has = |file: &PathBuf| file.extension().is_some_and(|ending| endings.iter().any(|allowed| ending == *allowed));
            assert!(entries(&group).iter().any(|file| !file.ends_with("resource.json") && has(file)), "{name} has no file");
            groups += 1;
        }
    }
    assert!(groups > 0);
}

/// An instrument is a sound file and the list of what lies where in it, of one name.
#[test]
fn every_instrument_is_a_sound_with_its_zones() {
    for group in entries(&Path::new(env!("CARGO_MANIFEST_DIR")).join("instruments")) {
        let files = entries(&group);
        let sounds: Vec<&PathBuf> = files.iter().filter(|file| file.extension().is_some_and(|ending| ending == "opus")).collect();
        let [sound] = sounds.as_slice() else { panic!("{} has {} sounds", group.display(), sounds.len()) };
        assert!(std::fs::read(sound).unwrap().starts_with(b"OggS"), "{}", sound.display());
        let zones: Value = serde_json::from_str(&std::fs::read_to_string(sound.with_extension("json")).unwrap()).unwrap();
        assert!(zones.is_object() || zones.is_array(), "{}", sound.display());
    }
}
