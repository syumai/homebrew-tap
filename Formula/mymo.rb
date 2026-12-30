class Mymo < Formula
  desc "Local Markdown viewer powered by k1LoW/mo and MyGo"
  homepage "https://syumai.github.io/mymo/"
  url "https://github.com/syumai/mymo/releases/download/v0.1.1/mymo-0.1.1-go.tar.gz"
  sha256 "8ce0f97e26494324edfa933564a9c100ab11209ce7cd4d0574f994b73c09c17e"
  license "MIT"

  depends_on "go" => :build

  def install
    ENV["GOPROXY"] = "off"
    ENV["GOTOOLCHAIN"] = "local"
    ENV["GOWORK"] = buildpath/"go.work"
    system "go", "tool", "mygo", "build", "-skip-dmg", "-skip-installer"

    arch = Hardware::CPU.arm? ? "arm64" : "amd64"
    if OS.mac?
      prefix.install "dist/darwin-#{arch}/mymo.app"
      bin.write_exec_script prefix/"mymo.app/Contents/MacOS/mymo"
    else
      cd "dist/linux-#{arch}" do
        libexec.install "mymo", "LICENSE", "LICENSE-mo", "notices", "icon.png"
        bin.write_exec_script libexec/"mymo"
        (share/"applications").install "mymo.desktop"
        (share/"icons/hicolor/1024x1024/apps").install "mymo.png"
      end
    end
  end

  def caveats
    <<~EOS
      Run mymo with a local Markdown file or folder, e.g. mymo README.md
      Update with brew upgrade syumai/tap/mymo. In-app updates are disabled.
    EOS
  end

  test do
    assert_path_exists bin/"mymo"
    if OS.mac?
      system "/usr/bin/codesign", "--verify", "--strict", prefix/"mymo.app"
    else
      assert_predicate libexec/"mymo", :executable?
      assert_path_exists libexec/"notices/mo.txt"
    end
  end
end
