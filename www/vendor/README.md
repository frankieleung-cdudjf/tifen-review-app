# www/vendor/ — 本地化前端库（无 CDN，离线可用）

> 来源：2026-12-08 经 `npm pack` 从 npm 官方源下载后，仅复制构建产物进仓库；
> 未复制 `node_modules`，仓库内无外部网络依赖。更新时重新 `npm pack` 对应版本并同步下表。

## 1. PDF.js — pdfjs-dist 4.10.38

| 文件 | 大小 | SHA-256 |
|---|---|---|
| `pdfjs/pdf.mjs` | 658,371 字节（643 KB） | `a209a2124baa35cbb9015b809926f1bcec9dd1c247296290e205dd9d76cb9128` |
| `pdfjs/pdf.worker.mjs` | 2,209,730 字节（2.2 MB） | `7c237f83fa56bce645d8af51d183c9c56ba7b2d2928ff42754dc7020bea36323` |

- 来源包：`pdfjs-dist@4.10.38`（4.x 稳定版；包内路径为 `build/pdf.mjs`，**不是** `dist/build/pdf.mjs`）
- 加载方式（ES Module，`file://` / Capacitor 均可）：
  ```html
  <script type="module">
    import * as pdfjsLib from './vendor/pdfjs/pdf.mjs';
    pdfjsLib.GlobalWorkerOptions.workerSrc = './vendor/pdfjs/pdf.worker.mjs';
    const pdf = await pdfjsLib.getDocument({ url: 'xxx.pdf' }).promise;
  </script>
  ```
  更稳妥的写法（worker 与主模块同源解析）：`workerSrc = new URL('./vendor/pdfjs/pdf.worker.mjs', import.meta.url).toString()`。
  注意：`pdf.mjs` 是自包含 webpack 包，无任何外部 `import`；worker 由 `import(workerSrc)` 动态加载，因此 `workerSrc` 必须指向本地文件，不可留空或指向 CDN。
- 核验：`node --input-type=module --check` 对两个文件均通过；离线实测：Node 下 import 本地 `pdf.mjs`，`version = 4.10.38`，用它打开 jsPDF 现场生成的 PDF，`numPages = 1`，通过。
- 备注：Node 环境下 import 会打印 `Warning: Please use the legacy build in Node.js environments.`，仅针对 Node，与浏览器 / Capacitor 无关，可忽略。

## 2. mammoth.js — mammoth 1.11.0

| 文件 | 大小 | SHA-256 |
|---|---|---|
| `mammoth/mammoth.browser.min.js` | 635,562 字节（621 KB） | `62773d3b21c7130342148e78abf7b97dbd3103463d3ffc5a68601a2a007e1cf1` |

- 来源包：`mammoth@1.11.0`（包内路径为根目录 `mammoth.browser.min.js`）
- 加载方式（UMD，全局变量 `mammoth`）：
  ```html
  <script src="vendor/mammoth/mammoth.browser.min.js"></script>
  <script>
    const { value } = await mammoth.convertToHtml({ arrayBuffer });
  </script>
  ```
- 核验：`node --check` 通过；离线实测：对现场制作的最小 `.docx` 调用 `convertToHtml`，返回 `<p>Hello mammoth offline</p>`，无警告信息，通过。
- 备注：文件中仅有一处 `https://` 字符串，是注释里的 jszip 文档链接，不会发起网络请求。

## 3. jsPDF — jspdf 3.0.4

| 文件 | 大小 | SHA-256 |
|---|---|---|
| `jspdf/jspdf.umd.min.js` | 419,224 字节（410 KB） | `0e2ca540064bc064b338700e82e1507772297a5ebf66bb85b83d7890abfa5131` |

- 来源包：`jspdf@3.0.4`（包内路径为 `dist/jspdf.umd.min.js`）
- 加载方式（UMD，全局变量 `window.jspdf.jsPDF`）：
  ```html
  <script src="vendor/jspdf/jspdf.umd.min.js"></script>
  <script>
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF();
    doc.text('Hello', 10, 10);
    doc.save('output.pdf');
  </script>
  ```
- 核验：`node --check` 通过；离线实测：`new jsPDF()` 生成 3,171 字节 PDF，可被本地 PDF.js 正常打开，通过。
- ⚠️ 唯一例外：文件内含一处 CDN 字符串 `https://cdnjs.cloudflare.com/ajax/libs/pdfobject/2.1.1/pdfobject.min.js`，**仅在调用 `doc.output('pdfobjectnewwindow')` 时**才会向新窗口写入 `<script src="…">` 加载它。常规用法（`save()` / `output('blob' | 'arraybuffer' | 'dataurlstring')`）完全离线。App 内**禁止使用 `pdfobjectnewwindow` 模式**；如确需该模式，可传 `pdfObjectUrl` 选项指向本地文件覆盖默认值。

## 离线核验汇总（2026-12-08）

- 三个文件均无 `import 'https://…'` / `from 'https://…'` 外部导入；`pdf.mjs` / `pdf.worker.mjs` 内无任何 `https://` 字符串。
- 语法检查：`pdf.mjs`、`pdf.worker.mjs`（module 模式）、`mammoth.browser.min.js`、`jspdf.umd.min.js`（`node --check`）全部通过。
- 功能实测（Node，无网络依赖）：jsPDF 生成 PDF → PDF.js 本地读取页数 → mammoth 转换 docx，全链路通过。
