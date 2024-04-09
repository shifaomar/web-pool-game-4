$(document).ready(function () {
  let isDragging = false;
  let startX, startY;

  $("#cueBall").on("mousedown", function (event) {
    console.log("Cue ball mousedown");
    // Ensure we get the position relative to the SVG, not the page
    const rect = this.getBoundingClientRect();
    //const x = event.clientX - rect.left; x position within the element.
    //const y = event.clientY - rect.top;  y position within the element.

    cueBallX = parseFloat($(this).attr("cx"));
    cueBallY = parseFloat($(this).attr("cy"));

    startX = cueBallX;
    startY = cueBallY;
    isDragging = true;

    // Assuming shotLine already exists in your SVG, just updating its position
    $("#shotLine").attr({
      x1: startX,
      y1: startY,
      x2: startX, // Initially, line end = start
      y2: startY,
      style: "display: inline",
    });
  });

  $(document).on("mousemove", function (event) {
    if (!isDragging) return;

    const svgElement = $("#poolTable svg")[0];
    const bbox = svgElement.getBoundingClientRect();
    const svgRect = svgElement.viewBox.baseVal;
    const scaleX = bbox.width / svgRect.width;
    const scaleY = bbox.height / svgRect.height;

    const svgOffset = $(svgElement).offset();
    const mouseX = (event.pageX - svgOffset.left) / scaleX;
    const mouseY = (event.pageY - svgOffset.top) / scaleY;

    $("#shotLine").attr({
      x2: mouseX,
      y2: mouseY,
    });
  });

  $(document).on("mouseup", function (event) {
    if (!isDragging) return;
    isDragging = false;

    // Hide the line
    $("#shotLine").attr("style", "display: none");

    // Additional code to calculate velocity and execute the shot can go here...
    let line = document.getElementById("shotLine");
    let x1 = parseFloat(line.getAttribute("x1"));
    let y1 = parseFloat(line.getAttribute("y1"));
    let x2 = parseFloat(line.getAttribute("x2"));
    let y2 = parseFloat(line.getAttribute("y2"));

    let velX = x2 - x1;
    let velY = y2 - y1;

    $.ajax({
      url: "/update-velocity",
      type: "POST", // Or 'GET' check
      data: JSON.stringify({
        cueBall: {
          velocityX: velX,
          velocityY: velY,
        },
      }),
      contentType: "application/json",
      success: function (response) {
        console.log("Velocity updated on server", response);
      },
      error: function (xhr, status, error) {
        console.log("An error occurred", error);
      },
    });
  });
});
