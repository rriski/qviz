{
  description = "QViz - Quantum Circuit Visualizer";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
    git-hooks.url = "github:cachix/git-hooks.nix";
  };

  outputs = {
    self,
    nixpkgs,
    flake-utils,
    git-hooks,
  }:
    flake-utils.lib.eachDefaultSystem (
      system: let
        pkgs = nixpkgs.legacyPackages.${system};
        pre-commit-check = git-hooks.lib.${system}.run {
          src = ./.;
          hooks = {
            ruff = {
              enable = true;
              args = ["--config" "./backend/pyproject.toml"];
            };
            ruff-format = {
              enable = true;
              args = ["--config" "./backend/pyproject.toml"];
            };
            commitizen = {
              enable = true;
            };
            markdownlint = {
              enable = true;
              settings.configuration = {
                MD013 = {
                  line_length = 120;
                  code_blocks = false;
                  tables = false;
                };
                MD024 = {
                  siblings_only = true;
                };
              };
            };
          };
        };
      in {
        checks = {
          pre-commit = pre-commit-check;
        };

        devShells.default = pkgs.mkShell {
          inherit (pre-commit-check) shellHook;
          name = "qviz-dev";

          packages = with pkgs; [
            uv
            ruff
            biome
            antlr
            commitizen
            markdownlint-cli
            python314
            nodejs_24
            podman
            podman-compose
          ];
        };
      }
    );
}
