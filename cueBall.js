$(document).ready(function () {
  let isDragging = false;
  let startX,
    startY,
    cueBall = $("#cueBall");

  cueBall.on("mousedown", function (event) {
    isDragging = true;
    startX = event.pageX;
    startY = event.pageY;
    event.preventDefault(); // Prevent text selection
    console.log("MouseDown on cueBall", startX, startY); // Debugging
  });

  $(document)
    .on("mousemove", function (event) {
      if (isDragging) {
        let dx = event.pageX - startX;
        let dy = event.pageY - startY;
        console.log("Mouse move", dx, dy); // Debugging
        // Here, you might update a line or just keep track of the mouse
      }
    })
    .on("mouseup", function (event) {
      if (isDragging) {
        isDragging = false;
        let endX = event.pageX;
        let endY = event.pageY;
        console.log("Mouse up", endX, endY); // Debugging
        // Calculate the velocity based on start and end points
        // You will need to translate this into a change in the pool table state
      }
    });
});

// document.addEventListener("DOMContentLoaded", (event) => {
//   console.log("DOM fully loaded and parsed");
//   document.getElementById("cueBall").addEventListener("mousedown", function () {
//     console.log("Cue ball mousedown event");
//   });
// });
