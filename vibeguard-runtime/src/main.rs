mod hook_checks;
mod hook_orchestrator;
mod logging;
mod setup;

use std::io::{self, Read, Write};
use std::process::ExitCode;

type Result<T> = std::result::Result<T, Box<dyn std::error::Error>>;

const USAGE: &str = "VibeGuard — native coding-agent hooks

Usage:
  vibeguard-runtime hook <claude|codex|grok|dsh> [--state-dir PATH]
  vibeguard-runtime install <claude|codex|grok|git> [--dry-run] [--home PATH] [--repo PATH]
  vibeguard-runtime install git-size [--dry-run] [--home PATH]
  vibeguard-runtime install claude --migrate-v1-hooks [--dry-run] [--home PATH]
  vibeguard-runtime uninstall <claude|codex|grok|git> [--home PATH] [--repo PATH]
  vibeguard-runtime uninstall git-size [--home PATH]
  vibeguard-runtime status <claude|codex|grok|git> [--home PATH] [--repo PATH]
  vibeguard-runtime status git-size [--home PATH]
  vibeguard-runtime pre-push
  vibeguard-runtime pre-commit
  vibeguard-runtime --version

Install registers hooks and removes its existing core instruction block.
Install --dry-run previews the planned changes without writing any files.
Claude Code edits that would grow a source file past 800 lines are
refused. Git integration is explicit and never overwrites an existing user hook. Status reports observed
facts and a read-only v1 inventory. It does not certify trust, complete
coverage, or task verification. Explicit --migrate-v1-hooks backs up Claude
settings and removes recognized v1 hook invocations; it does not edit crontab.
Pass --repo to include that repository's root instructions and Git hooks.
The git-size target applies per home, not per repository.
";

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match run(&args) {
        Ok(code) => ExitCode::from(code),
        Err(error) => {
            eprintln!("VibeGuard: {error}");
            // Protocol/runtime failures remain visible; hosts own their handling.
            ExitCode::from(2)
        }
    }
}

fn run(args: &[String]) -> Result<u8> {
    match args.first().map(String::as_str) {
        None | Some("--help") if args.len() <= 1 => {
            print!("{USAGE}");
            Ok(0)
        }
        Some("--version") if args.len() == 1 => {
            println!("vibeguard-runtime {}", env!("CARGO_PKG_VERSION"));
            Ok(0)
        }
        Some("hook") => hook_orchestrator::run(&args[1..]),
        Some("install" | "uninstall" | "status") => setup::run(&args[0], &args[1..]),
        Some("pre-push") if args.len() == 1 => hook_checks::pre_push(&read_stdin()?),
        Some("pre-commit") if args.len() == 1 => hook_checks::pre_commit::run(),
        _ => Err("unknown command or arguments; run vibeguard-runtime --help".into()),
    }
}

fn read_stdin() -> Result<String> {
    let mut input = String::new();
    io::stdin()
        .take(4 * 1024 * 1024 + 1)
        .read_to_string(&mut input)?;
    if input.len() > 4 * 1024 * 1024 {
        return Err("hook input exceeds 4 MiB".into());
    }
    Ok(input)
}

fn print_json(value: &impl serde::Serialize) -> Result<()> {
    let mut out = io::stdout().lock();
    serde_json::to_writer(&mut out, value)?;
    writeln!(out)?;
    Ok(())
}
