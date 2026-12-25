// node brand.mjs <exe> <icon.ico> <version>: gives the Electron exe the game's name and icon.
import fs from 'node:fs'
import { NtExecutable, NtExecutableResource, Resource, Data } from 'resedit'
const [exePath, icoPath, version] = process.argv.slice(2)
const exe = NtExecutable.from(fs.readFileSync(exePath)), res = NtExecutableResource.from(exe)
const icons = Data.IconFile.from(fs.readFileSync(icoPath)).icons.map(i => i.data)
for (const g of Resource.IconGroupEntry.fromEntries(res.entries)) Resource.IconGroupEntry.replaceIconsForResource(res.entries, g.id, g.lang, icons)
for (const v of Resource.VersionInfo.fromEntries(res.entries)) {
  const [a, b, c] = version.split('.').map(Number)
  v.setFileVersion(a, b, c, 0, 1033); v.setProductVersion(a, b, c, 0, 1033)
  v.setStringValues({ lang: 1033, codepage: 1200 }, { FileDescription: 'Simples', ProductName: 'Simples', CompanyName: 'Karoteno', LegalCopyright: '', OriginalFilename: 'Simples.exe', InternalName: 'simples' })
  v.outputToResourceEntries(res.entries)
}
res.outputResource(exe)
fs.writeFileSync(exePath, Buffer.from(exe.generate()))
