$(document).ready(function(){

  $('#toggle-label-form').click(function(e){
    e.preventDefault();
    $('#labeling-viewlet ul.activeLabels, #labeling-viewlet form').toggle();
  });
  $('#labeling-viewlet form input.closeForm').click(function(e){
    e.preventDefault();
    $('#labeling-viewlet ul.activeLabels').show();
    $('#labeling-viewlet form').hide();
  });

  // Capture phase on the document: the edit label form is injected in a
  // modal after page load and the modal stops the click propagation, so
  // neither a direct nor a delegated (bubbling) handler would run.
  document.addEventListener('click', function(e) {
    var box = e.target.closest ? e.target.closest('.colorBox') : null;
    if (!box) {
      return;
    }
    var $box = $(box);
    var $form = $box.closest('form');
    $form.find('.colorBox').removeClass('selected');
    $box.addClass('selected');
    $form.find('input[name=color]').val($box.data('color'));
  }, true);

  $('.labelItem.globLabel').click(function() {
    $(this).toggleClass('selected');
    $(this).toggleClass(
      'labelcolor-' + $(this).find('.labelColor').data('color'));

    if( window.tabbedview === undefined ) {
      return;
    }

    var labels_prop;
    if (tabbedview.prop('labels')) {
      labels_prop = tabbedview.prop('labels').split(',');
    } else {
      labels_prop = [];
    }

    if($(this).hasClass('selected')) {
      labels_prop.push($(this).data('label-id'));
    } else {
      var index = labels_prop.indexOf($(this).data('label-id'));
      if(index !== -1) {
        labels_prop.splice(index, 1);
      }
    }

    tabbedview.prop('labels', labels_prop.join(','));
    // tabbedview.prop('labels', $(this).data('label-id'));
    tabbedview.reload_view();
  });


  $('.pers-edit-1').click(function(){
    var $label = $(this)
    var $container = $label.closest('#active_url');
    var data = {'label_id': $label.data('label_id'), 'active': $label.data('active')}
    $.ajax({
      type: "POST",
      url: $container.data('obj_url') + "/pers-labeling/pers_update",
      data: data,
      cache: false,
      dataType: "json",
      success: function(result){
       if(result.ret=='ok'){
        $label.toggleClass('labelcolor-inactive labelcolor-' + $label.data('o_color'));
        $label.attr('data-active', result.new_status)
        $label.data('active', result.new_status)
       }
      }
    });
  });

});
