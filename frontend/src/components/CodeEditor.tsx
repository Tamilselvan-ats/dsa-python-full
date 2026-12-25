import Editor from "@monaco-editor/react";

export function CodeEditor({
  value,
  onChange,
  height = "380px",
  readOnly = false,
}: {
  value: string;
  onChange: (next: string) => void;
  height?: string;
  readOnly?: boolean;
}) {
  return (
    <div className="overflow-hidden rounded-xl border border-[#262631] bg-[#0d0d12]">
      <Editor
        height={height}
        defaultLanguage="python"
        theme="vs-dark"
        value={value}
        onChange={(v) => onChange(v ?? "")}
        loading={
          <div className="flex h-full items-center justify-center bg-[#0d0d12] text-xs text-[#9ca3af]">
            Loading Monaco Python editor...
          </div>
        }
        options={{
          minimap: { enabled: false },
          fontSize: 13,
          fontFamily: "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace",
          tabSize: 4,
          insertSpaces: true,
          automaticLayout: true,
          scrollBeyondLastLine: false,
          readOnly,
          lineNumbersMinChars: 3,
          padding: { top: 12, bottom: 12 },
          renderLineHighlight: "line",
        }}
      />
    </div>
  );
}
