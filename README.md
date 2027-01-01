<!-- Header -->
<p align="center">
  <img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/header.svg" width="100%" alt="Srećko Ivanović - Computer Science & IT student at FERI Maribor"/>
</p>

Third-year Computer Science & IT student (professional bachelor's) at **FERI, University of Maribor**, Slovenia.
I build Windows desktop apps in C#/.NET and tools for embedded firmware and its security.
I also like working close to the system in C: Linux, STM32 and MPI.

## NotchWin

<a href="https://github.com/SreckoIvanovic/NotchWin"><img align="right" width="320" src="https://raw.githubusercontent.com/SreckoIvanovic/NotchWin/main/docs/notchwin-wide.webp" alt="The notch opens under the mouse, skips a song, shows the networks, the system, the weather and the calendar, changes its color, and closes again"/></a>

A Dynamic Island-style notch for Windows with music, quick controls, a file shelf, system stats, a timer, weather and notifications.

- Published in the **[Microsoft Store](https://apps.microsoft.com/detail/9P9Q5R62G2FV)**, on [GitHub](https://github.com/SreckoIvanovic/NotchWin/releases/latest), on [winget](https://github.com/microsoft/winget-pkgs/tree/master/manifests/s/SreckoIvanovic/NotchWin) and in my [Scoop bucket](https://github.com/SreckoIvanovic/scoop-bucket)
- C#, WPF, .NET 10, WinRT and Win32
- More than 400 unit tests, and CI that builds the Store package on every pull request
- [Trailer with sound](https://github.com/SreckoIvanovic/NotchWin/raw/main/docs/trailer.mp4) (one minute, 8.1 MB)

**[Code and screenshots →](https://github.com/SreckoIvanovic/NotchWin)**

<br clear="right"/>

## Gimme Ten

<a href="https://github.com/SreckoIvanovic/gimme-ten"><img align="right" width="320" src="https://raw.githubusercontent.com/SreckoIvanovic/gimme-ten/main/docs/screenshots/break.webp" alt="A blind comes down over the desktop, somebody does three squats, and the blind goes up again"/></a>

A Windows app that covers your screen every 45 minutes and only lets go after ten squats.

- Published in the **[Microsoft Store](https://apps.microsoft.com/detail/9MWLZSPQSG1D)**, on [GitHub](https://github.com/SreckoIvanovic/gimme-ten/releases/latest), on [winget](https://github.com/microsoft/winget-pkgs/tree/master/manifests/s/SreckoIvanovic/GimmeTen) and in my [Scoop bucket](https://github.com/SreckoIvanovic/scoop-bucket)
- The camera counts the squats on your computer: pictures are never saved and never sent
- C#, WPF, .NET 10, WinRT and Win32
- More than 600 tests, and CI that runs the finished app on two versions of Windows

**[Code and screenshots →](https://github.com/SreckoIvanovic/gimme-ten)**

<br clear="right"/>

## Unclose

<a href="https://github.com/SreckoIvanovic/unclose"><img align="right" width="320" src="https://raw.githubusercontent.com/SreckoIvanovic/unclose/main/docs/screenshots/reopen.webp" alt="A folder window with three tabs is closed by mistake, Ctrl+Shift+T is pressed, and the window comes back"/></a>

Ctrl+Shift+T for all of Windows: it reopens the last closed program, document or folder with all its tabs.

- On [GitHub](https://github.com/SreckoIvanovic/unclose/releases/latest), on [winget](https://github.com/microsoft/winget-pkgs/tree/master/manifests/s/SreckoIvanovic/Unclose) and in my [Scoop bucket](https://github.com/SreckoIvanovic/scoop-bucket)
- Word, Excel and PowerPoint come back with the exact document, in the same place on the screen
- C#, WPF, .NET 10 and Win32, without any network code
- More than 180 unit tests, and CI that presses the real shortcut on two versions of Windows

**[Code and screenshots →](https://github.com/SreckoIvanovic/unclose)**

<br clear="right"/>

## FirmBOM

A command line tool that reads an STM32CubeMX project and writes its software bill of materials (SBOM, CycloneDX 1.6).

```text
COMPONENT                 VERSION  STATUS
STM32F3xx_HAL_Driver      1.5.8    confirmed-by-hash
cmsis-device-f3           2.3.8    confirmed-by-hash
CMSIS-Core                5.1      confirmed-by-hash
STM32_USB_Device_Library  2.5.3    confirmed-by-hash
```

- Covers 25 STM32 families and confirms versions by comparing file hashes with ST's releases
- 98 of 98 versions correct on a new sample of 31 public projects
- Python without runtime dependencies, with unit tests and CI

**[Code and measurements →](https://github.com/SreckoIvanovic/firmbom)**

## More projects

<p align="center">
  <a href="https://github.com/SreckoIvanovic/linux-systems-programming"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-linux-systems-programming.svg" width="49%" alt="linux-systems-programming"/></a>
  <a href="https://github.com/SreckoIvanovic/stm32-computer-systems-design"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-stm32-computer-systems-design.svg" width="49%" alt="stm32-computer-systems-design"/></a>
  <a href="https://github.com/SreckoIvanovic/parallel-distributed-computing-mpi"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-parallel-distributed-computing-mpi.svg" width="49%" alt="parallel-distributed-computing-mpi"/></a>
  <a href="https://github.com/TimotejZavski/projektne_naloge"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-projektne_naloge.svg" width="49%" alt="projektne_naloge"/></a>
  <a href="https://github.com/SreckoIvanovic/rain-photo-app"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-rain-photo-app.svg" width="49%" alt="rain-photo-app"/></a>
  <a href="https://github.com/SreckoIvanovic/computer-graphics-blender-unity-ar"><img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/repo-computer-graphics-blender-unity-ar.svg" width="49%" alt="computer-graphics-blender-unity-ar"/></a>
</p>

<sub>In the team project I wrote a large part of the .NET MAUI Blazor mobile app (GPS, MQTT messages, sync with the REST API), API tests, the CI pipeline and the Docker setup for the vision service.</sub>

## Tech stack

<table align="center">
  <tr>
    <td align="center" width="150"><b>Languages</b></td>
    <td><img src="https://skillicons.dev/icons?i=c,cpp,cs,py,js,php,kotlin,html,css&perline=9" alt="Languages"/></td>
  </tr>
  <tr>
    <td align="center"><b>Web & data</b></td>
    <td><img src="https://skillicons.dev/icons?i=react,vite,nodejs,express,mongodb,mysql&perline=9" alt="Web"/></td>
  </tr>
  <tr>
    <td align="center"><b>Desktop & mobile</b></td>
    <td><img src="https://skillicons.dev/icons?i=dotnet,electron,androidstudio,unity,blender,godot&perline=9" alt="Desktop and mobile"/></td>
  </tr>
  <tr>
    <td align="center"><b>Systems & tools</b></td>
    <td><img src="https://skillicons.dev/icons?i=linux,bash,powershell,docker,cmake,git,github,vscode,visualstudio&perline=9" alt="Systems and tools"/></td>
  </tr>
  <tr>
    <td align="center"><b>Vision & hardware</b></td>
    <td><img src="https://skillicons.dev/icons?i=opencv,arduino,raspberrypi&perline=9" alt="Vision and hardware"/>
      &nbsp;<img src="https://img.shields.io/badge/STM32-03234B?style=for-the-badge&logo=stmicroelectronics&logoColor=white" height="40" alt="STM32"/>
      <img src="https://img.shields.io/badge/MPI%20%2F%20OpenMP-0b0f1a?style=for-the-badge&logo=intel&logoColor=22d3ee" height="40" alt="MPI / OpenMP"/></td>
  </tr>
</table>

## GitHub at a glance

<p align="center">
  <img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/stats.svg" width="49%" alt="GitHub stats"/>
  <img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/languages.svg" width="49%" alt="Most used languages"/>
</p>
<p align="center">
  <img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/activity.svg" width="99%" alt="Contribution activity"/>
</p>

<details>
<summary><b>My courses at FERI, with links to the coursework</b></summary>
<br/>

<sub>Professional bachelor's programme, 3 years · 180 ECTS · ✅ done · ⚡ now · 🔜 next · 📂 links lead to my coursework on GitHub</sub>

<table>
  <tr>
    <th width="33%">✅ Year 1 - foundations</th>
    <th width="33%">✅ Year 2 - building software</th>
    <th width="33%">⚡ Year 3 - specialisation</th>
  </tr>
  <tr valign="top">
    <td>
      💻 Programming I & II <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-1/c-cpp">📂</a> <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-1/programming-ii-cpp">📂</a><br/>
      🧮 Data structures<br/>
      🔢 Algorithm basics<br/>
      🌐 Introduction to the web <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-1/web">📂</a><br/>
      🛠️ Modern programming tools<br/>
      🏗️ Computer organisation & architecture<br/>
      🐧 Introduction to operating systems<br/>
      🖥️ Introduction to computer science<br/>
      📐 Mathematics I · 🗣️ technical English
    </td>
    <td>
      🔁 Algorithms in practice <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/algorithms-cpp">📂</a><br/>
      🗄️ Databases I <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/databases-mysql">📂</a><br/>
      📡 Computer networks <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/networking">📂</a><br/>
      📱 Platform-specific app development <a href="https://github.com/SreckoIvanovic/street-workout-locator">📂</a><br/>
      🎛️ User interfaces <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/media-player-wpf">📂</a> <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/media-player-electron">📂</a><br/>
      🧰 Software systems development<br/>
      🌍 Web application development <a href="https://github.com/SreckoIvanovic/rain-photo-app">📂</a> <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/php-news-mvc">📂</a><br/>
      ⚙️ System administration & embedded software <a href="https://github.com/SreckoIvanovic/linux-systems-programming">📂</a><br/>
      👁️ Computer vision basics <a href="https://github.com/SreckoIvanovic/feri-coursework/tree/main/year-2/computer-vision-opencv">📂</a><br/>
      📊 Basics of statistics<br/>
      🤝 Team project: Blazor · React + Node · sysadmin · YOLOv8 <a href="https://github.com/TimotejZavski/projektne_naloge">📂</a><br/>
      🔣 Programming languages · 🔢 discrete maths
    </td>
    <td>
      ⚡ Parallel & distributed computing <a href="https://github.com/SreckoIvanovic/parallel-distributed-computing-mpi">📂</a><br/>
      ⚡ Computer graphics & animation <a href="https://github.com/SreckoIvanovic/computer-graphics-blender-unity-ar">📂</a><br/>
      ⚡ Computer systems design <a href="https://github.com/SreckoIvanovic/stm32-computer-systems-design">📂</a><br/>
      ⚡ Digital forensics <sub>(free elective)</sub><br/>
      🧠 Machine learning & knowledge discovery<br/>
      🧬 Evolutionary algorithms<br/>
      🔌 Embedded systems<br/>
      🎬 Multimedia · 🎮 game development<br/>
      🔜 Professional internship<br/>
      🔜 Bachelor's thesis 🎓
    </td>
  </tr>
</table>

</details>

<p align="center">
  <img src="https://raw.githubusercontent.com/SreckoIvanovic/SreckoIvanovic/output/footer.svg" width="100%" alt=""/>
</p>
