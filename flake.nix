{
  description = "QViz - Quantum Circuit Visualizer";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = {
    self,
    nixpkgs,
    flake-utils,
  }:
    flake-utils.lib.eachDefaultSystem (
      system: let
        pkgs = nixpkgs.legacyPackages.${system};
      in {
        packages.default = pkgs.python314;

        devShells.default = pkgs.mkShell {
          name = "qviz-dev";

          packages = with pkgs; [
            uv
            ruff
          ];

          shellHook = ''
            echo "🔬 QViz Development Environment"
            echo "Python: $(python --version)"
          '';
        };
      }
    );
}
