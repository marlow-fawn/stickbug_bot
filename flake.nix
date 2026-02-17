{
  description = "Train station python env for online ML";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
    let 
      system = "x86_64-linux";
      pkgs = import nixpkgs {inherit system; };

      python = pkgs.python313;

      libs = with pkgs; [
        stdenv.cc.cc
        libuv
      ];
    in 
    {
      devShells.${system}.default = pkgs.mkShell {
        buildInputs = libs ++ [
          python
          pkgs.uv
          pkgs.python313Packages.discordpy
          pkgs.python313Packages.python-dotenv
        ];

        LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath libs;
        
        shellHook = ''
          if [ ! -d ".venv" ]; then
            uv venv .venv
          fi

          source .venv/bin/activate
          
          if [ ! -f pyproject.toml ]; then
            uv init
          fi
        '';
      };
    };
}
